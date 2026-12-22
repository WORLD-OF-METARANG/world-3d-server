<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-20T20:32:07Z | c0ed0af27921 -->
<div dir="ltr" lang="ru-RU" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / world-3d-server" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/world-3d-server" />
  <meta itemprop="programmingLanguage" content="Node.js 22 ESM, gRPC/Protobuf, WebSocket, MongoDB 8, Envoy 1.32.2, Nginx, Unity Linux DGS" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/docs/i18n/README.ja.md)
> **Governance Role (`3d-spatial-unity` · `REPO-029`):** Производственный монорепозиторий 3D-бэкенда **Мира МетаРанг** (**Node.js `22.22.3` ESM**, `53,392` строк кода в `211` модулях, **`785`** индексированных символов). Объединяет нативный gRPC (`@grpc/grpc-js`), двунаправленный стриминг `RealtimeStreamService.Open`, WebSocket-маршрутизатор, аллокатор и теплый пул выделенных серверов Linux (`gameServerControl`), `RS256 JWT` + `/.well-known/jwks.json`, шифрованный (`AES-256-GCM`) мост с `sso-core`, конфигурации Envoy `1.32.2` (gRPC-Web) и Nginx (Brotli WebGL), а также 77-модульную подсистему **Voice V4–V8 + направленная маршрутизация + `VoiceNpcPublisher`**.
<!-- METARANG-7LANG-HEADER-END -->

# `WORLD-OF-METARANG / world-3d-server` (Производственный 3D-сервер MetaRang: gRPC, Realtime, Voice V8 и управление DGS)

Производственный монорепозиторий 3D-бэкенда **Мира МетаРанг** (**Node.js `22.22.3` ESM**, `53,392` строк кода в `211` модулях, **`785`** индексированных символов). Объединяет нативный gRPC (`@grpc/grpc-js`), двунаправленный стриминг `RealtimeStreamService.Open`, WebSocket-маршрутизатор, аллокатор и теплый пул выделенных серверов Linux (`gameServerControl`), `RS256 JWT` + `/.well-known/jwks.json`, шифрованный (`AES-256-GCM`) мост с `sso-core`, конфигурации Envoy `1.32.2` (gRPC-Web) и Nginx (Brotli WebGL), а также 77-модульную подсистему **Voice V4–V8 + направленная маршрутизация + `VoiceNpcPublisher`**.

> **Уведомление о безопасности и публичном репозитории: Никогда не фиксируйте производственные учетные данные, ключи подписи JWT/RSA, закрытые ключи TLS, секреты `.env` или незашифрованные токены в публичных ветках, задачах или Pull Request. Сообщайте об уязвимостях конфиденциально согласно `SECURITY.md`.**

---

## 1. Архитектурная роль и 4D-таксономия управления

Производственный монорепозиторий 3D-бэкенда **Мира МетаРанг** (**Node.js `22.22.3` ESM**, `53,392` строк кода в `211` модулях, **`785`** индексированных символов). Объединяет нативный gRPC (`@grpc/grpc-js`), двунаправленный стриминг `RealtimeStreamService.Open`, WebSocket-маршрутизатор, аллокатор и теплый пул выделенных серверов Linux (`gameServerControl`), `RS256 JWT` + `/.well-known/jwks.json`, шифрованный (`AES-256-GCM`) мост с `sso-core`, конфигурации Envoy `1.32.2` (gRPC-Web) и Nginx (Brotli WebGL), а также 77-модульную подсистему **Voice V4–V8 + направленная маршрутизация + `VoiceNpcPublisher`**.

| Измерение управления | Подтвержденное значение из кода | Каноническая ссылка |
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

## 2. Межрепозиторная архитектура и топология исполнения

### 2.1 Блок-схема зависимостей и радиуса влияния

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

### 2.2 Диаграмма последовательности пространственного рантайма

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

## 3. Анатомия кодовой базы и полная матрица экспортируемых символов (AST)

### 3.1 Проверенная структура каталогов репозитория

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

### 3.2 Экспортируемые символы и протокольный интерфейс

Full `785`-symbol snapshot is archived in `WORLD-OF-METARANG/code-graph/snapshots/repos/world-3d-server.symbols.json`:

| Символ / Сервис | Тип | Файл и строка |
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

## 4. Матрица верификации контрактов, протоколов и межрепозиторных связей

### 4.1 Проверка паритета Protobuf, вебхуков и 3D-ассетов

| Связанный репозиторий / Контракт | Протокол / Интерфейс | Статус аудита |
| :--- | :--- | :--- |
| `shared-contracts/proto/world3d/**` | 7 `.proto` files (`auth`, `common`, `user`, `health`, `realtime`, `realtime_stream`, `voiceNpcPublisher`) | VERIFIED 7/7 100% BYTE-FOR-BYTE SHA-256 PARITY |
| `ai-npc-engine` | `metaverse.voice.npc.v1.VoiceNpcPublisher` (`AuthorizeSession`, `Publish`, `SetRecordingConsent`, `CloseSession`) | VERIFIED (`sha256: 19010f8031b7ff9e`) |
| `sso-core` / `core-microservices` | `accounts.irpsc.com` (`/oauth/token`, `/api/me`, `/api/features/build/completed`) | VERIFIED (`AES-256-GCM` + `scryptSync` token encryption at rest) |
| `world-3d-client` | Envoy gRPC-Web (`:8081`), Nginx Brotli WebGL (`/game/*.br`), WS & DGS tickets | VERIFIED (CORS hardening queued in `MR-W3S-02-EDGE-HARDEN`) |

### 4.2 Канонический пример интеграции и протокола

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

## 5. Точные команды установки, синхронизации, сборки и локальной проверки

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

## 6. Матрица конфигурации окружения, целей сборки и рантайма

| Ключ конфигурации / Цель | Плоскость исполнения | Операционная роль и граница безопасности |
| :--- | :--- | :--- |
| `JWT_ACCESS_PRIVATE_KEY_PATH` / `PUBLIC` | Auth & JWKS | RS256 PEM keypair used by `TokenService` and exported via `GET /.well-known/jwks.json`. |
| `GAME_SERVER_CONTROL_ENABLED` & `GAME_SERVER_SERVICE_SECRET` | Dedicated Server Control | Must be >= 64 characters (never default `change_me`); enforced by `gameServerServiceToken.js`. |
| `MICROSERVICE_TOKEN_URL` / `CLIENT_ID` / `CLIENT_SECRET` | SSO / Microservice Bridge | OAuth client credentials for `accounts.irpsc.com`; cached tokens encrypted via `MICROSERVICE_TOKEN_ENCRYPTION_SECRET`. |
| `NODE_OPTIONS` (PM2) | Voice V8 Directional | `--import=file:///home/world3d/apps/metaverse-server/src/voice/directional/voiceDirectionalRoutingExtension.js`. |
| `ENVOY_CONFIG` / `NGINX_SITE` | Edge Transport | Envoy `1.32.2` on `127.0.0.1:8081` (gRPC-Web) behind Nginx `1.18.0` TLS + Brotli WebGL. |

---

## 7. 4-ступенчатая Zero-Override политика `ci-actions@v2` и реестр аудита

### 7.1 Четыре обязательных барьера качества и безопасности

| Обязательный шлюз | Переиспользуемый workflow (`ci-actions@v2`) | Детерминированная область проверки |
| :--- | :--- | :--- |
| Шлюз 1: `governance` | `reusable-pr-governance.yml@v2` | Проверяет заголовок Conventional Commit, подпись DCO (`Signed-off-by`), `Citizen-ID` (`HM-\d{4,10}`), `Task-UID` и привязку `Closes WORLD-OF-METARANG/<repo>#<num>`. |
| Шлюз 2: `auto-ci` + `domain-pr-gates` | `reusable-auto-ci.yml@v2` и `reusable-domain-pr-gates.yml@v2` | Запускает определение стека, валидацию JSON/YAML/схем, модульные/самодиагностические тесты, проверку 3D v5 (`gate-3d-v5-analysis`) и строгий контроль LF. |
| Шлюз 3: `security-gate` | `reusable-security-gate.yml@v2` | Выполняет сканирование секретов Gitleaks, статический анализ Semgrep SAST, аудит зависимостей Trivy, контроль 40-символьных SHA Actions и AI Red-Team без обходов. |
| Шлюз 4: `ai-spec-gate` | `reusable-ai-spec-gate.yml@v2` | Сверяет diff PR построчно с обязательными требованиями задачи `task-hub` и двуязычным отчетом передачи `docs/tasks/<TASK-UID>/README.md`. |

### 7.2 Активные замечания безопасности и архитектуры (`AUDIT-v2026.12.19-R3`)

| ID находки | Критичность | Файл:Строка | Подтвержденные факты аудита |
| :--- | :---: | :--- | :--- |
| `SEC-W3S-01` | **HIGH** | `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13` | **Production Envoy CORS allows plaintext `http://localhost:3000/3001` & Nginx serves `/completed-buildings.json` with wildcard `*`** — The production VPS Envoy configuration whitelists four local HTTP origins (`http://localhost:3000`, `http://127.0.0.1:3000`, `http://localhost:3001`, `http://127.0.0.1:3001`) alongside `https://dev-world-3d.metarang.com`, while Nginx exposes `/completed-buildings.json` with `Access-Control-Allow-Origin "*"`. |
| `SEC-W3S-02` | **HIGH** | `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js` | **7/7 `gameServerControl` selftests fail due to 64-char secret policy drift & missing `npm test` script in `server/package.json`** — `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars`, breaking all 7 committed `gameServerControl/*.selftest.js` suites (which pass 26-char secrets like `phase1_selftest_secret_123`). Furthermore, `server/package.json:7-9` defines only `"start": "nodemon src/index.js"` with no `test` script, so `ci-actions@v2` `ci-node` cannot execute either the passing voice suites or the broken control-plane selftests. |
| `SEC-W3S-03` | **MEDIUM** | `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3` | **Hardcoded staging/legacy host defaults (`dev-world-3d.metarang.com`, `accounts.irpsc.com`) and single static JWKS key without key-ring rotation** — Nginx server config targets `dev-world-3d.metarang.com` and microservice defaults point to `accounts.irpsc.com`; `server/src/http/jwks.js` exposes a single static RSA public key from disk without dual-key zero-downtime rotation. |
| `SEC-W3S-04` | **HIGH** | `.github/workflows/metarang-core.yml:16-36` | **CI workflow `ai-spec-gate` missing `security-gate` dependency & overly broad top-level `write` permissions** — `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, risking concurrent Gemini `429` rate-limit collisions with `security-gate/ai-redteam`, and top-level permissions grant `contents/pull-requests/issues/security-events: write` across all jobs. |

---

## 8. Issue-First рабочий процесс `task-hub`, начисление XP и 5 хранилищ управления

Любые инженерные или документационные изменения в 40-репозиторной экосистеме **Мир МетаРанг (WORLD-OF-METARANG)** выполняются строго через единую точку входа `WORLD-OF-METARANG/task-hub`. Прямые пуши в `main` запрещены. Участники получают утвержденный `Task-UID`, привязывают подзадачу целевого репозитория через GitHub Sub-Issues API до отправки ветки, подписывают каждый коммит флагом `-s` (DCO), оформляют двуязычный отчет в `docs/tasks/<TASK-UID>/README.md` и открывают Pull Request по 4-секционному шаблону XP Ledger. После слияния система автоматически начисляет верифицированный XP, обновляет международное open-source резюме и отправляет подписанную квитанцию в профильную группу Bale.

**Синхронизированный архив в 5 хранилищах управления (`AUDIT-v2026.12.19-R3`):**
- **Vault 1 (`audit-engine`):** `catalog/3d-spatial-unity/world-3d-server/FORENSIC_DOSSIER.md` & `technical-analysis.json` (`v2.3.0`)
- **Vault 2 (`code-graph`):** `snapshots/repos/world-3d-server.symbols.json` (`785` symbols)
- **Vault 3 (`repo-topology`):** `topology/agents-guides/world-3d-server.GEMINI.md` (mirrored to root `GEMINI.md`)
- **Vault 4 (`executive-specs`):** `architecture/dossiers/3d-spatial-unity/world-3d-server-charter.md`
- **Vault 5 (`metarang-media`):** `geo-dossiers/world-3d-server.md` (`Schema.org/SoftwareSourceCode`)

</div>

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `world-3d-server` · `3d-unity` / `3d-spatial-unity` (`ci_profile: game-server`) — Authoritative multiplayer spatial state & presence server for Unity 6 worlds | سرور همگام‌سازی فضایی و حضور چندنفره دنیای سه‌بعدی متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** [`app-reactjs`](https://github.com/WORLD-OF-METARANG/app-reactjs) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **Потребители вниз по потоку (`LOCKSTEP`):** [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-GIS-08`](https://github.com/WORLD-OF-METARANG/world-3d-server/blob/main/server/src/gameServerControl/allocation/gameServerAllocator.js#L36-L40) (getAssignedRooms) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
