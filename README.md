# 🌱 note-garden

> 我的技术知识花园 —— 按自己的理解梳理，边学边修正，持续生长。

每个专题以 `<专题>/index.html` 为唯一入口，静态 HTML 自包含，直接双击或通过 [GitHub Pages](https://zxiaor.github.io/note-garden/) 在线阅读。

## 📚 专题目录

| 专题 | 状态 | 内容概览 |
|---|---|---|
| [🧱 前端八股](frontend/index.html)（[框架篇](frontend/index.html) / [JS·TS篇](frontend/js-ts.html) / [CSS布局篇](frontend/css-layout.html) / [工程化篇](frontend/engineering.html)） | ✅ 已完成 | **框架篇**：React/Vue 推拉模型 · 九维对照与三步答题法；**JS·TS篇**：内存与GC · 闭包/this/原型链 · Promise 并发与事件循环 · TS 收窄与工具类型；**CSS篇**：盒模型与 BFC · Flex/Grid 排障 · 层叠上下文与 GPU 合成层；**工程化篇**：ESM 摇树 · Vite/Webpack · pnpm · 微前端与性能监控 |
| [🧠 Gemini 4 Carbon 开发者指南](ai/index.html) | ✅ 已完成 | Carbon vs Argon 选型 · 1M 统一窗口超长解码 · Interactions API 变更 · 长程基线验证闭环与 `/swarm` 多智能体 |
| [🌙 Anthropic Agent 记忆架构](ai/memory.html) | ✅ 已完成 | 极小常驻目录 · Wiki 双链真值库 · RRF 混合检索 · 离线做梦 (Dreaming) 整理 · 91.3 万次会话分心税 |
| [🎯 RAG 工程全链路专栏](ai/rag-retrieval.html)（[① 检索原理与底座篇](ai/rag-retrieval.html) / [② 数据准备与查询演进篇](ai/rag-pipeline.html) / [③ 评估指标与治理排障篇](ai/rag-governance.html)） | ✅ 已完成 | **① 检索原理与底座篇**：稠密向量三处静默坑 · BM25 手算与五路中文分词/稀疏权衡 · RRF 与交叉精排 · 可过滤 HNSW 沙盒与 SQLite/Qdrant 选型；**② 数据准备与查询演进篇**：实时状态与聚合入库边界 · 外部多源标准化（Firecrawl/MCP Fetch/Defuddle） · 复杂 PDF 三阶解析与五路正文切块/AST 切分 · 路由缓存/改写/两轮 CRAG 到带防空转护栏的 Agentic RAG；**③ 评估指标与治理排障篇**：四维观测数据大盘 · 防过拟合三集分离与阈值标定 · 时效时间窗/Alias 蓝绿追平/零信任 RBAC · 审计日志五层排障与生产闭环 |
| [🛡️ Agent 系统工程全栈专栏](ai/sse-idempotency.html)（[① 传输与幂等篇](ai/sse-idempotency.html) / [② 上下文与记忆篇](ai/context-memory.html) / [③ 运行时与治理篇](ai/agent-production.html) / [④ 源码与框架横评篇](pi-agent/guide.html)） | ✅ 已完成 | **① 传输与幂等篇**：SSE 分块与防缓冲 · fetch 跨块粘包解析 · Redis Stream 可恢复流 · Idempotency-Key 状态机；**② 上下文与记忆篇**：上下文腐烂四类治理 · 7 层 KV Cache 窗口栈 · 冷热恢复与锯齿压缩 · SQL/Vector 双轨异步记忆；**③ 运行时与治理篇**：Workflow 选型 · ACI 动态挂载 · 间接注入与零信任沙箱 · HITL 断点落库 · 流式 UI 帧与三层 Evals；**④ 源码与框架横评篇**：Pi 12 子包双层循环 · 工具三道防线与 QuickJS 沙箱 · 6 段逆向切分压缩与 4 类模型协议工具折叠 · 容器降权盲测与 7 大主流框架横评 |
| [🤖 Coding Agent (pi) 12 站单步交互调试器](pi-agent/index.html) | ✅ 已完成 | 单步推演一次完整 Agent 任务内存快照：会话树 · Skills 与 MCP 发现 · 双层工具循环 · 前置检查 · 运行期插话 · 上下文压缩 |
| [🐬 MySQL · 基础与实战篇](mysql/index.html) / [📘 原理篇](mysql/principles.html) | ✅ 已完成 | 全景定位与组件选型 · Docker上手与Go/Node连接 · 字段选型速查与JSON生成列 · 窗口函数/递归CTE · 防超卖/慢日志/ORM N+1 · 9大业务场景落地 · Online DDL/备份PITR/读写分离/分库分表 · 10题自测+15题速记 · 常问/深挖分级内核（16KB页 · 冷热LRU · B+树阶数 · ReadView · 临键锁退化 · 两阶段提交） |
| [🐘 PostgreSQL · 基础与实战篇](postgres/index.html) / [📘 原理篇](postgres/principles.html) | ✅ 已完成 | 全景定位与存储选型 · Docker上手与四级目录/Go/Node连接 · JSONB/数组/范围与事务性DDL · UPSERT/LATERAL/窗口函数/防环递归CTE · 六类索引与pg_stat_statements/N+1 · 8大业务场景(多租户RLS/软删除/复合游标/防撞单排他约束/可靠队列/Outbox/pgvector) · Online DDL/膨胀调参/PITR/分区 · 常问/深挖分级内核（8KiB页与TOAST · Clock-Sweep · 23B元组头MVCC与SSI · Lehman-Yao/GIN/BRIN · HOT与防回卷） |
| [🧱 Redis · 基础与实战篇](redis/index.html) / [📘 原理篇](redis/principles.html) | ✅ 已完成 | 全景定位与选型边界 · Docker 快速上手与双语言连接 · 5+3 类型(JS类比/避坑) · Cache-Aside 双写时序与三大异常 · 登录态/限流三演进/排行榜/延迟关单/分布式锁/Stream 九大实战 · 持久化淘汰与集群跨槽 · 上线必知与 10 题自测 · 常问/深挖分级内核原理 |
| [🐹 Go · 基础与实战篇](go/index.html) / [📘 原理篇](go/principles.html) | ✅ 已完成 | 全景对比与 JS 思维切换 · 切片共享/JSON 四大坑与分层错误 · Worker Pool/errgroup 与防泄漏 · MySQL/Redis/JWT中间件/HTTP重试/SSE/MQ/CLI 八大业务实战 · slog/优雅停机/单测/Docker/pprof 上线与 10 题自测 · 常问/深挖分级 GMP/hchan/TCMalloc/混合写屏障 GC 原理 |
| [🟢 Node.js · 基础与实战篇](node/index.html) / [📘 原理篇](node/principles.html) | ✅ 已完成 | 全景选型 · Fastify + zod · 七大业务场景（DB/JWT/大文件流/SSE/重试/队列/CLI） · TS + Docker 上线排障 · libuv 事件循环 · Stream 背压 · V8 分代 GC |
| [🖥️ Linux 与操作系统 · 基础与实战篇](os/index.html) / [📘 原理篇](os/principles.html) | ✅ 已完成 | 硬件速度金字塔与选型 · Docker 终端沙箱与 scp/tar · rwx 权限/软硬链接/日志三剑客 · 进程信号与 systemd 托管 · 虚拟内存 available/Page Cache/epoll 直觉 · 八大线上排障场景(端口冲突/lsof删文件不腾盘/句柄耗尽/高Load诊断/OOM查凶/systemd/日志统计/flock防重入) · SSH 加固与 sysctl 基线 · 常问/深挖分级内核原理 |
| [🐳 Docker · 基础与实战篇](docker/index.html) / [📘 原理篇](docker/principles.html) | ✅ 已完成 | 全景定位与选型边界 · 国内加速与 docker run 参数拆解 · 命名卷/绑定挂载与自定义网桥 DNS · 分层缓存与多阶段 Dockerfile 瘦身 · Compose 健康检查等待 · 八大业务场景(中间件全家桶/Go/Node/SPA/全栈隔离/跨架构/爆盘排障/回滚) · 上线防线与 10 题自测 · 常问/深挖分级内核（Namespace/PID 1 · Cgroups CFS 节流与 OOM · Overlay2 CoW · veth+iptables NAT · containerd-shim 与 Seccomp） |
| [🔀 Git · 基础与实战篇](git/index.html) | ✅ 已完成 | 四区流转与选型边界 · SSH 与 .gitignore · 三棵树与四类对象心智模型 · switch/merge/rebase 与解冲突 · restore/reset/revert/reflog 急救 · GitHub Flow 与提交规范 · 八大救火场景(Worktree/Cherry-pick/错分支/filter-repo/游离HEAD/bisect) · 分支保护/Hooks/LFS 与 11 题自测 |
| [🚀 CI/CD · 基础与实战篇](cicd/index.html) | ✅ 已完成 | CI/持续交付/持续部署边界与选型 · 5 分钟 GitHub Actions 门禁闭环 · Job 虚拟机隔离与 DAG 矩阵 · 并发取消与锁文件/BuildKit 多层缓存 · Secrets 脱敏与 OIDC 无密钥授权 · 一次构建多处部署与滚动/蓝绿/金丝雀对比 · 八大交付场景(伴生 DB 测试/GHCR 推仓/Compose 自动回滚/Pages/Tag 发版/Monorepo/DB 安全迁移/定时告警) · 自托管 Runner 与 SHA 供应链防线 |
| [🌍 从本地到上线 · 网站部署与安全实战](deploy/index.html) | ✅ 已完成 | 单机 Nginx + Compose 全站练习 · DNS/HTTPS · 端口与防火墙 · MySQL/Redis 持久化 · 私有图片中转/直传与完成校验 · 手动到自动发布 · 备份监控、上线清单与自测 |
| [📨 消息队列 · 基础与实战篇](mq/index.html) / [📘 原理篇](mq/principles.html) | ✅ 已完成 | 全景定位与选型边界 · 六大概念与消费组模型 · Docker KRaft 与 Go/Node 跑通 · 七大业务场景(发券/削峰/日志/同步/本地消息表/延迟/死信) · 三段防丢与三类幂等 · 局部保序与积压排障 · 上线必知与 10 题自测 · 零拷贝/时间轮/ISR/Leader Epoch 内核原理 |
| [🌐 浏览器 · 基础与实战篇](browser/index.html) / [📘 原理篇](browser/principles.html) | ✅ 已完成 | 全栈定位与容器选型 · 本地前后端联调与 DevTools · URL/Fetch 超时取消 · DOM 事件委托与 defer · 宏微任务与 Web Worker · 四大存储/双轨缓存与 CORS · 八大业务场景(搜索竞态/防重Cookie/评论草稿/首屏图片/分片上传/发版白屏/跨子域SSO/火焰图SOP) · CSP/Nginx 上线防线与 10 题自测 · 常问/深挖分级内核原理 |
| [🛡️ 服务端稳定性 · 基础与实战篇](backend/index.html) / [📘 原理篇](backend/principles.html) | ✅ 已完成 | 七件套链路分工与压测靶场 · 分阶段超时/IdleReader/重试预算 · 4xx过滤熔断与Lua令牌桶 · 写接口幂等与防IDOR/SSRF · 七大业务场景(Outbox/支付回调/动态配额/Expand-Contract迁移/SSE排水) · K8s探针与燃烧率告警 · 常问/深挖分级原理（利特尔法则/亚稳态雪崩 · Jitter分布 · LeapArray与GCRA · 自适应节流 · Keep-Alive与K8s 502竞态） |
| [📹 音视频与 WebRTC · 基础与实战篇](webrtc/index.html) / [📘 原理篇](webrtc/principles.html) | ✅ 已完成 | 五步通话全景地图与初体验 · 媒体标签与流媒体选型 · 设备轨道热切换 · WebSocket 信令与 DataChannel · Vue 3 封装与 AI 实时语音 · Opus/YUV/GOP 推导 · SDP 与对称型 NAT 穿透 · 弱网 QoS 闭环与 SFU 大小流 |

---

🌿 由 MySQL 开始，慢慢种。
