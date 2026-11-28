#!/usr/bin/env python3
"""Extract the article's Go sequence example, compile it, and check failure paths.

Run: python3 scripts/check-mq-examples.py
Uses a temporary Go module pinned to the article's kafka-go version. No broker needed.
The test copy substitutes only the Reader constructor with a fake; the original
snippet is compiled unchanged in its own package. Dependencies may need downloading.
"""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


class Blocks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == 'pre':
            self.current = dict(attrs).get('id')
            if self.current:
                self.blocks[self.current] = ''

    def handle_endtag(self, tag):
        if tag == 'pre':
            self.current = None

    def handle_data(self, data):
        if self.current:
            self.blocks[self.current] += data


def blocks(path):
    parsed = Blocks()
    parsed.feed((ROOT / path).read_text())
    return parsed.blocks


PRELUDE = '''package example
import (
    "context"
    "encoding/json"
    "fmt"
    "time"
    "github.com/segmentio/kafka-go"
)
'''
TESTS = r'''package example
import (
    "context"
    "errors"
    "io"
    "testing"
    "github.com/segmentio/kafka-go"
)
type fakeReader struct {
    fetches, commits int
    commitErr error
    closed bool
}
func (r *fakeReader) FetchMessage(context.Context) (kafka.Message, error) {
    r.fetches++
    if r.fetches > 1 { return kafka.Message{}, io.EOF }
    return kafka.Message{Key: []byte("ORD_1"), Value: []byte(`{"step":"PAID"}`), Offset: 10}, nil
}
func (r *fakeReader) CommitMessages(context.Context, ...kafka.Message) error {
    r.commits++
    return r.commitErr
}
func (r *fakeReader) Close() error { r.closed = true; return nil }
func install(r *fakeReader) { newReader = func(kafka.ReaderConfig) readerAPI { return r } }
func TestPermanentFailureDoesNotCommitOrReadNext(t *testing.T) {
    r := &fakeReader{}; install(r)
    want := errors.New("db unavailable"); calls := 0
    err := ConsumeOrderInSequence(context.Background(), nil, func(context.Context, []byte) error {
        calls++; return want
    })
    if !errors.Is(err, want) || calls != 5 || r.commits != 0 || r.fetches != 1 || !r.closed {
        t.Fatalf("err=%v calls=%d reader=%+v", err, calls, r)
    }
}
func TestTransientFailureCommitsOnlyAfterSuccess(t *testing.T) {
    r := &fakeReader{}; install(r); calls := 0
    err := ConsumeOrderInSequence(context.Background(), nil, func(context.Context, []byte) error {
        calls++
        if r.commits != 0 { t.Fatal("premature commit") }
        if calls == 1 { return errors.New("transient") }; return nil
    })
    if !errors.Is(err, io.EOF) || calls != 2 || r.commits != 1 || !r.closed {
        t.Fatalf("err=%v calls=%d reader=%+v", err, calls, r)
    }
}
func TestCommitFailureStopsBeforeNextMessage(t *testing.T) {
    want := errors.New("commit failed"); r := &fakeReader{commitErr: want}; install(r)
    err := ConsumeOrderInSequence(context.Background(), nil, func(context.Context, []byte) error { return nil })
    if !errors.Is(err, want) || r.fetches != 1 || r.commits != 1 || !r.closed {
        t.Fatalf("err=%v reader=%+v", err, r)
    }
}
func TestCancellationDuringRetryDoesNotCommit(t *testing.T) {
    r := &fakeReader{}; install(r); ctx, cancel := context.WithCancel(context.Background())
    err := ConsumeOrderInSequence(ctx, nil, func(context.Context, []byte) error {
        cancel(); return errors.New("retry")
    })
    if !errors.Is(err, context.Canceled) || r.commits != 0 || r.fetches != 1 || !r.closed {
        t.Fatalf("err=%v reader=%+v", err, r)
    }
}
func TestWriterReliability(t *testing.T) {
    w := NewOrderSequenceWriter([]string{"localhost:9092"})
    if w.Async || w.RequiredAcks != kafka.RequireAll { t.Fatal("unsafe writer") }

}
func TestPinnedConsumerDefaults(t *testing.T) {
    cfg := kafka.ConsumerGroupConfig{ID: "test", Brokers: []string{"localhost:9092"}, Topics: []string{"orders"}}
    if err := cfg.Validate(); err != nil { t.Fatal(err) }
    if cfg.StartOffset != kafka.FirstOffset { t.Fatalf("start=%d", cfg.StartOffset) }
}
'''


def main():
    seq = blocks('mq/sections/05-order-backlog.html')['code-ord-seq']
    with tempfile.TemporaryDirectory(prefix='mq-article-check-') as name:
        work = Path(name)
        (work / 'go.mod').write_text('module mqarticlecheck\n\ngo 1.22\n\nrequire github.com/segmentio/kafka-go v0.4.47\n')
        original = work / 'original'
        original.mkdir()
        (original / 'sequence.go').write_text(PRELUDE + seq)
        # Compile additional edited snippets, supplying their documented imports.
        scenarios = blocks('mq/sections/03-scenarios.html')
        for ident, imports in [
            ('code-sc-outbox', ['context', 'database/sql', 'encoding/json', 'fmt']),
            ('code-sc-dlq', ['context', 'strconv', 'time']),
        ]:
            snippet = re.sub(r'^import "strconv"\s*', '', scenarios[ident])
            dest = work / ident
            dest.mkdir()
            header = 'package example\nimport (\n' + ''.join(f'"{x}"\n' for x in imports)
            header += '"github.com/segmentio/kafka-go"\n)\n'
            (dest / 'example.go').write_text(header + snippet)
        tested = seq.replace('r := kafka.NewReader(', 'r := newReader(')
        seam = '''
type readerAPI interface {
    FetchMessage(context.Context) (kafka.Message, error)
    CommitMessages(context.Context, ...kafka.Message) error
    Close() error
}
var newReader func(kafka.ReaderConfig) readerAPI
'''
        (work / 'sequence.go').write_text(PRELUDE + tested + seam)
        (work / 'sequence_test.go').write_text(TESTS)
        subprocess.run(['go', 'mod', 'tidy'], cwd=work, check=True)
        subprocess.run(['go', 'test', '-v', './...'], cwd=work, check=True)
    print('PASS: original Go snippets compile; six regression checks pass (no live Kafka).')


if __name__ == '__main__':
    main()
