<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:32:07Z | c0ed0af27921 -->
<div dir="ltr" lang="zh-CN" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / world-3d-server" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/world-3d-server" />
  <meta itemprop="programmingLanguage" content="Node.js 22 ESM, gRPC/Protobuf, WebSocket, MongoDB 8, Envoy 1.32.2, Nginx, Unity Linux DGS" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7)：** [English](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ja.md)
> **Governance Role (`3d-spatial-unity` · `REPO-029`):** **梅塔朗元宇宙世界** 生产级 3D 后端单体仓库（**Node.js `22.22.3` ESM**，`211` 个核心模块共 `53,392` 行代码，已索引 **`785`** 个导出符号）。集成原生 gRPC（`@grpc/grpc-js`）、双向实时流（`RealtimeStreamService.Open`）、WebSocket 游戏路由、Linux 专用游戏服务器分配与热池保活（`gameServerControl`）、`RS256 JWT` 与 `/.well-known/jwks.json`、`AES-256-GCM` 加密 `sso-core` 桥接、Envoy `1.32.2`（gRPC-Web）与 Nginx Brotli WebGL 边缘配置，以及 77 模块 **Voice V4–V8 定向空间语音与 NPC 语音发布器（`VoiceNpcPublisher`）**。
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG / world-3d-server`（3D 元宇宙生产级 gRPC、实时引擎、V8 空间语音与专用服务器控制平面）

**梅塔朗元宇宙世界** 生产级 3D 后端单体仓库（**Node.js `22.22.3` ESM**，`211` 个核心模块共 `53,392` 行代码，已索引 **`785`** 个导出符号）。集成原生 gRPC（`@grpc/grpc-js`）、双向实时流（`RealtimeStreamService.Open`）、WebSocket 游戏路由、Linux 专用游戏服务器分配与热池保活（`gameServerControl`）、`RS256 JWT` 与 `/.well-known/jwks.json`、`AES-256-GCM` 加密 `sso-core` 桥接、Envoy `1.32.2`（gRPC-Web）与 Nginx Brotli WebGL 边缘配置，以及 77 模块 **Voice V4–V8 定向空间语音与 NPC 语音发布器（`VoiceNpcPublisher`）**。

> **安全与公开仓库声明：严禁向公开分支、Issue 或 Pull Request 提交生产环境凭据、JWT/RSA 签名私钥、TLS 私钥、`.env` 密钥或明文令牌。安全漏洞请严格依照 `SECURITY.md` 进行私密披露。**

---

## 1. 架构角色与四维治理分类法 (4D Taxonomy)

**梅塔朗元宇宙世界** 生产级 3D 后端单体仓库（**Node.js `22.22.3` ESM**，`211` 个核心模块共 `53,392` 行代码，已索引 **`785`** 个导出符号）。集成原生 gRPC（`@grpc/grpc-js`）、双向实时流（`RealtimeStreamService.Open`）、WebSocket 游戏路由、Linux 专用游戏服务器分配与热池保活（`gameServerControl`）、`RS256 JWT` 与 `/.well-known/jwks.json`、`AES-256-GCM` 加密 `sso-core` 桥接、Envoy `1.32.2`（gRPC-Web）与 Nginx Brotli WebGL 边缘配置，以及 77 模块 **Voice V4–V8 定向空间语音与 NPC 语音发布器（`VoiceNpcPublisher`）**。

| 治理维度 | 源码实证基准值 | 权威参考 |
| :--- | :--- | :--- |
| **Repository ID & Package** | `REPO-029` · `WORLD-OF-METARANG/world-3d-server` · `metaverse-grpc-server@1.0.0` (Node.js `22.22.3` ESM) | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `3d-spatial-unity` (3D Spatial World, Unity 6 & 3D Asset Pipeline) | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | Spatial-Unity-GIS (`nodejs-grpc-envoy-dedicated-gameserver`) | `repo-topology/topology/repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-1-Mission-Critical` | `executive-specs/architecture/org-40-taxonomy.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`95%`** | `audit-engine` Forensic Vault |
| **Baseline Commit SHA (`origin/main`)** | `d9c507b86296a2f5469cfc8c12427370d3596cd1` | `git rev-parse origin/main` |
| **Codebase Footprint** | **`300`** tracked files · **`211`** non-test modules (`53,392` LOC) · **`24`** test/selftest files | Direct AST & Git scan of `origin/main` |
| **Exported Public Symbols** | **`785`** indexed AST / protocol / workflow symbols | `code-graph/snapshots/repos/world-3d-server.symbols.json` |
| **License & Ownership** | `AGPL-3.0-only` · CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Atomic-Lock Peers** | `world-3d-client`, `shared-contracts`, `core-microservices`, `sso-core`, `ai-npc-engine`, `ci-actions` | Cross-repo dependency mesh |
| **Primary Domains & Bale Group** | `dev-world-3d.metarang.com`, `accounts.irpsc.com`, `world.metarang.com` · `repo:world-3d-server` (`team_chat_id: 4662887635`) | `github-bale-router/kv-seed.json` |

---

## 2. 跨仓库架构与执行拓扑

### 2.1 跨仓库依赖与影响半径流程图

```mermaid
flowchart LR
    C["world-3d-client (WebGL / Native / XR)"] -->|"HTTPS :443 + Brotli /game/*"| N["Nginx 1.18.0 Edge TLS"]
    N -->|"/metaverse.v1.*"| EV["Envoy 1.32.2 gRPC-Web (:8081)"]
    N -->|"/health, /ws, /.well-known/jwks.json"| APP["Node.js 22 Metaverse Server (:8080)"]
    EV -->|"HTTP/2 gRPC"| GRPC["Native gRPC + RealtimeStreamService"]
    APP -->|"Mongoose 9.1.5"| DB[("MongoDB 8.0.23")]
    APP -->|"Single-use Tickets + Warm Pool"| DGS["Linux Dedicated Game Server"]
    NPC["ai-npc-engine"] -->|"VoiceNpcPublisher gRPC Opus Stream"| VOICE["Voice V4-V8 Directional Engine"]
    APP -->|"AES-256-GCM OAuth Bridge"| SSO["sso-core (accounts.irpsc.com)"]
```

### 2.2 空间运行时与协议交互时序图

```mermaid
sequenceDiagram
    participant Client as world-3d-client
    participant Edge as Nginx + Envoy 1.32.2
    participant Core as world-3d-server (Node.js 22)
    participant NPC as ai-npc-engine
    Client->>Edge: gRPC-Web AuthService.Login
    Edge->>Core: HTTP/2 gRPC AuthService.Login
    Core-->>Client: RS256 JWT (verified via /.well-known/jwks.json)
    Client->>Core: RealtimeStreamService.Open (bidirectional stream)
    NPC->>Core: VoiceNpcPublisher.AuthorizeSession + Publish(stream VoiceNpcFrame)
    Core-->>Client: Directional V8 voice frames + authoritative room updates
```

---

## 3. 代码库解剖与完整导出符号矩阵 (AST)

### 3.1 经代码实证的仓库目录结构

```text
world-3d-server/
├── server/
│   ├── package.json                 # Node.js 22 ESM (@grpc/grpc-js, ws, mongoose, jsonwebtoken, bcryptjs)
│   ├── .env.example                 # Runtime configuration contract
│   ├── protos/                      # 6 canonical .proto contracts (100% SHA-256 match with shared-contracts)
│   │   ├── auth/auth.proto
│   │   ├── common/{common,user}.proto
│   │   ├── health.proto
│   │   └── realtime/{realtime,realtime_stream}.proto
│   └── src/
│       ├── index.js                 # Unified HTTP/WS/gRPC/Voice/GameServerControl bootstrap
│       ├── core/auth/ & domain/auth/# RS256 TokenService, AuthService, bcryptjs PasswordService
│       ├── http/jwks.js             # GET /.well-known/jwks.json JWK exporter
│       ├── transport/grpc/          # Native gRPC server, auth/health handlers, interceptors
│       ├── realTime/                # WS + gRPC streaming transport, lobby, rooms, presence, chat, npcRoutes
│       ├── gameServerControl/       # DGS allocator, warmPoolKeepAlive, single-use tickets, 7 selftests
│       ├── integrations/microservice/# AES-256-GCM encrypted sso-core/accounts.irpsc.com OAuth bridge
│       └── voice/                   # 77 modules: V4-V8 runtimes, directional routing, recording, VoiceNpcPublisher.proto, 2 test suites
├── infrastructure/
│   ├── envoy/envoy.vps.yaml         # Envoy 1.32.2 gRPC-Web listener (127.0.0.1:8081)
│   ├── nginx/sites-available/metaverse-server # TLS + Brotli WebGL (/game/*.wasm.br) + gRPC/WS proxy
│   ├── pm2/ecosystem.config.cjs     # PM2 7.0.1 (metaverse-server + metaverse-warm-pool)
│   └── systemd/                     # pm2-world3d.service, envoy-metaverse.service
└── docs/                            # REPOSITORY_CONTRACT.md, RUNTIME_BASELINE_2026-08-26.md
```

### 3.2 导出符号与协议接口清单

Full `785`-symbol snapshot is archived in `WORLD-OF-METARANG/code-graph/snapshots/repos/world-3d-server.symbols.json`:

| 符号 / 服务 | 类型 | 源文件与行号 |
| :--- | :--- | :--- |
| `MetaRang Unified Governance & CI` | `workflow` | `.github/workflows/metarang-core.yml:5` |
| `AuthService` | `proto_service` | `server/protos/auth/auth.proto:8` |
| `RegisterRequest` | `proto_message` | `server/protos/auth/auth.proto:26` |
| `LoginRequest` | `proto_message` | `server/protos/auth/auth.proto:32` |
| `RefreshRequest` | `proto_message` | `server/protos/auth/auth.proto:37` |
| `GetUserDataRequest` | `proto_message` | `server/protos/auth/auth.proto:41` |
| `LogoutRequest` | `proto_message` | `server/protos/auth/auth.proto:46` |
| `LogoutAllDevicesRequest` | `proto_message` | `server/protos/auth/auth.proto:50` |
| `RegisterResponse` | `proto_message` | `server/protos/auth/auth.proto:59` |
| `LoginResponse` | `proto_message` | `server/protos/auth/auth.proto:68` |
| `RefreshResponse` | `proto_message` | `server/protos/auth/auth.proto:77` |
| `GetUserDataResponse` | `proto_message` | `server/protos/auth/auth.proto:86` |
| `LogoutResponse` | `proto_message` | `server/protos/auth/auth.proto:92` |
| `GetMicroserviceUserDataRequest` | `proto_message` | `server/protos/auth/auth.proto:97` |
| `MicroserviceUserProfile` | `proto_message` | `server/protos/auth/auth.proto:100` |
| `GetMicroserviceUserDataResponse` | `proto_message` | `server/protos/auth/auth.proto:109` |
| `Empty` | `proto_message` | `server/protos/common/common.proto:7` |
| `Error` | `proto_message` | `server/protos/common/common.proto:9` |
| `User` | `proto_message` | `server/protos/common/user.proto:7` |
| `HealthService` | `proto_service` | `server/protos/health.proto:9` |
| `HealthReply` | `proto_message` | `server/protos/health.proto:13` |
| `RealtimeEnvelope` | `proto_message` | `server/protos/realtime/realtime.proto:5` |
| `RealtimeService` | `proto_service` | `server/protos/realtime/realtime.proto:14` |
| `RealtimeStreamService` | `proto_service` | `server/protos/realtime/realtime_stream.proto:9` |
| `RealtimeRawJson` | `proto_message` | `server/protos/realtime/realtime_stream.proto:15` |

---

## 4. 跨仓库契约、协议与绑定核验矩阵

### 4.1 Protobuf、Webhook 与 3D 资产契约一致性核验

| 对等仓库 / 契约 | 协议 / 接口 | 审计核验状态 |
| :--- | :--- | :--- |
| `shared-contracts/proto/world3d/**` | 7 `.proto` files (`auth`, `common`, `user`, `health`, `realtime`, `realtime_stream`, `voiceNpcPublisher`) | VERIFIED 7/7 100% BYTE-FOR-BYTE SHA-256 PARITY |
| `ai-npc-engine` | `metaverse.voice.npc.v1.VoiceNpcPublisher` (`AuthorizeSession`, `Publish`, `SetRecordingConsent`, `CloseSession`) | VERIFIED (`sha256: 19010f8031b7ff9e`) |
| `sso-core` / `core-microservices` | `accounts.irpsc.com` (`/oauth/token`, `/api/me`, `/api/features/build/completed`) | VERIFIED (`AES-256-GCM` + `scryptSync` token encryption at rest) |
| `world-3d-client` | Envoy gRPC-Web (`:8081`), Nginx Brotli WebGL (`/game/*.br`), WS & DGS tickets | VERIFIED (CORS hardening queued in `MR-W3S-02-EDGE-HARDEN`) |

### 4.2 标准协议集成与调用示例

```javascript
// server/src/voice/npc/voiceNpcPublisher.proto + server/src/http/jwks.js
// Canonical VoiceNpcPublisher gRPC contract (100% SHA-256 synced with shared-contracts):
//   service VoiceNpcPublisher {
//     rpc AuthorizeSession(VoiceNpcSessionRequest) returns (VoiceNpcSessionResult);
//     rpc Publish(stream VoiceNpcFrame) returns (VoiceNpcPublishResult);
//     rpc SetRecordingConsent(VoiceNpcRecordingConsentRequest) returns (VoiceNpcOperationResult);
//     rpc CloseSession(VoiceNpcSessionCloseRequest) returns (VoiceNpcOperationResult);
//   }
// Execute passing voice protocol & complete roadmap test suites:
//   node server/src/voice/tests/runVoiceProtocolV1Tests.js
//   node server/src/voice/tests/runVoiceCompleteRoadmapTests.js
```

---

## 5. 精确安装、同步、构建与本地验证命令

```bash
# 1. Install Node.js 22 ESM dependencies
cd server && npm ci

# 2. Run verified passing Voice Protocol V1 & Complete Roadmap test suites (2/2 PASS)
node src/voice/tests/runVoiceProtocolV1Tests.js
node src/voice/tests/runVoiceCompleteRoadmapTests.js

# 3. Verify 7/7 Protobuf byte-for-byte SHA-256 parity with shared-contracts
sha256sum protos/auth/auth.proto protos/common/common.proto protos/common/user.proto   protos/health.proto protos/realtime/realtime.proto protos/realtime/realtime_stream.proto   src/voice/npc/voiceNpcPublisher.proto

# 4. Run development server (configure server/.env from server/.env.example first)
npm start
```

---

## 6. 环境配置、构建目标与运行时参数矩阵

| 配置键 / 构建目标 | 执行平面 | 运行职责与安全边界 |
| :--- | :--- | :--- |
| `JWT_ACCESS_PRIVATE_KEY_PATH` / `PUBLIC` | Auth & JWKS | RS256 PEM keypair used by `TokenService` and exported via `GET /.well-known/jwks.json`. |
| `GAME_SERVER_CONTROL_ENABLED` & `GAME_SERVER_SERVICE_SECRET` | Dedicated Server Control | Must be >= 64 characters (never default `change_me`); enforced by `gameServerServiceToken.js`. |
| `MICROSERVICE_TOKEN_URL` / `CLIENT_ID` / `CLIENT_SECRET` | SSO / Microservice Bridge | OAuth client credentials for `accounts.irpsc.com`; cached tokens encrypted via `MICROSERVICE_TOKEN_ENCRYPTION_SECRET`. |
| `NODE_OPTIONS` (PM2) | Voice V8 Directional | `--import=file:///home/world3d/apps/metaverse-server/src/voice/directional/voiceDirectionalRoutingExtension.js`. |
| `ENVOY_CONFIG` / `NGINX_SITE` | Edge Transport | Envoy `1.32.2` on `127.0.0.1:8081` (gRPC-Web) behind Nginx `1.18.0` TLS + Brotli WebGL. |

---

## 7. 零绕过四重门禁 (`ci-actions@v2`) 治理与活跃审计发现

### 7.1 四道强制性 Zero-Override CI/CD 硬门禁

| 强制门禁 | 可复用工作流 (`ci-actions@v2`) | 确定性强制检查范围 |
| :--- | :--- | :--- |
| 门禁 1：`governance` | `reusable-pr-governance.yml@v2` | 校验 Conventional Commit 标题、DCO 法律签名（`Signed-off-by`）、公民编号（`HM-\d{4,10}`）、`Task-UID` 及子 Issue 关联。 |
| 门禁 2：`auto-ci` + `domain-pr-gates` | `reusable-auto-ci.yml@v2` 与 `reusable-domain-pr-gates.yml@v2` | 执行技术栈检测、JSON/YAML/Schema 校验、原生单元/自测套件、3D v5 资产分析门禁（`gate-3d-v5-analysis`）与严格 LF 换行符校验。 |
| 门禁 3：`security-gate` | `reusable-security-gate.yml@v2` | 在零绕过策略下执行 Gitleaks 密钥扫描、Semgrep 静态分析、Trivy 依赖漏洞审计、40 位 Action SHA 固定及 AI 红队审查。 |
| 门禁 4：`ai-spec-gate` | `reusable-ai-spec-gate.yml@v2` | 逐行核验 PR 差异是否完全满足关联 `task-hub` 任务的强制规格及双语交接文档 `docs/tasks/<TASK-UID>/README.md`。 |

### 7.2 活跃安全与架构审计清单 (`AUDIT-v2026.12.19-R3`)

| 发现编号 | 严重级别 | 文件与行号锚点 | 代码级审计证据 |
| :--- | :---: | :--- | :--- |
| `SEC-W3S-01` | **HIGH** | `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13` | **Production Envoy CORS allows plaintext `http://localhost:3000/3001` & Nginx serves `/completed-buildings.json` with wildcard `*`** — The production VPS Envoy configuration whitelists four local HTTP origins (`http://localhost:3000`, `http://127.0.0.1:3000`, `http://localhost:3001`, `http://127.0.0.1:3001`) alongside `https://dev-world-3d.metarang.com`, while Nginx exposes `/completed-buildings.json` with `Access-Control-Allow-Origin "*"`. |
| `SEC-W3S-02` | **HIGH** | `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js` | **7/7 `gameServerControl` selftests fail due to 64-char secret policy drift & missing `npm test` script in `server/package.json`** — `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars`, breaking all 7 committed `gameServerControl/*.selftest.js` suites (which pass 26-char secrets like `phase1_selftest_secret_123`). Furthermore, `server/package.json:7-9` defines only `"start": "nodemon src/index.js"` with no `test` script, so `ci-actions@v2` `ci-node` cannot execute either the passing voice suites or the broken control-plane selftests. |
| `SEC-W3S-03` | **MEDIUM** | `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3` | **Hardcoded staging/legacy host defaults (`dev-world-3d.metarang.com`, `accounts.irpsc.com`) and single static JWKS key without key-ring rotation** — Nginx server config targets `dev-world-3d.metarang.com` and microservice defaults point to `accounts.irpsc.com`; `server/src/http/jwks.js` exposes a single static RSA public key from disk without dual-key zero-downtime rotation. |
| `SEC-W3S-04` | **HIGH** | `.github/workflows/metarang-core.yml:16-36` | **CI workflow `ai-spec-gate` missing `security-gate` dependency & overly broad top-level `write` permissions** — `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, risking concurrent Gemini `429` rate-limit collisions with `security-gate/ai-redteam`, and top-level permissions grant `contents/pull-requests/issues/security-events: write` across all jobs. |

---

## 8. `task-hub` Issue-First 协作流程、XP 归属与五大治理金库

**梅塔朗元宇宙世界 (WORLD-OF-METARANG)** 40 仓库生态中的所有工程与文档变更均遵循以 `WORLD-OF-METARANG/task-hub` 为唯一入口的 Issue-First 生命周期，严禁直接推送 `main` 分支。贡献者需在推送分支前通过 GitHub Sub-Issues API 将目标仓库子 Issue 挂载至父级 `task-hub` 任务，使用 `git commit -s` 进行 DCO 签名，在 `docs/tasks/<TASK-UID>/README.md` 编写双语交付文档，并按四段式 XP 账本模板提交 PR。合并后系统将自动核算可验证 XP、更新国际开源履历并向仓库对应的 Bale 工作群发送签名回执。

**已同步的五大治理金库档案 (`AUDIT-v2026.12.19-R3`)：**
- **Vault 1 (`audit-engine`):** `catalog/3d-spatial-unity/world-3d-server/FORENSIC_DOSSIER.md` & `technical-analysis.json` (`v2.3.0`)
- **Vault 2 (`code-graph`):** `snapshots/repos/world-3d-server.symbols.json` (`785` symbols)
- **Vault 3 (`repo-topology`):** `topology/agents-guides/world-3d-server.GEMINI.md` (mirrored to root `GEMINI.md`)
- **Vault 4 (`executive-specs`):** `architecture/dossiers/3d-spatial-unity/world-3d-server-charter.md`
- **Vault 5 (`metarang-media`):** `geo-dossiers/world-3d-server.md` (`Schema.org/SoftwareSourceCode`)

</div>

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `world-3d-server` · `3d-unity` / `3d-spatial-unity` (`ci_profile: game-server`) — Authoritative multiplayer spatial state & presence server for Unity 6 worlds | سرور همگام‌سازی فضایی و حضور چندنفره دنیای سه‌بعدی متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **下游消费方（`LOCKSTEP` 协同节点）:** [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices)
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-GIS-08`](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40) (getAssignedRooms) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
