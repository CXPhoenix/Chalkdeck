# T-0010 安全審查報告（stage 7）

## 範圍

| 項目 | 值 |
|---|---|
| Epic／票 | 0008-open-slide-2-6-upgrade／T-0010 |
| Worktree | `.worktrees/T-0010` |
| 分支 | `tickets/T-0010/open-slide-2-6-upgrade` |
| Base | `fde3940bc6fd734a6a914df9e072c6788bb272c4`（`origin/main`，PR #18 合併後） |
| Merge-base | 同 base |
| HEAD | `675ae443244cc26a3ac5628f808f4e0c77d9bed7`（共 18 個 commit） |
| 分層 | 只有已 commit 的變更；pending diff 0 bytes，untracked 檔案 0 個 |
| 程式碼範圍 | `package.json`、`open-slide.config.ts`、`pnpm-lock.yaml`、同步進來的 `.agents/skills/create-theme/SKILL.md`、票的驗證 driver `.proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py`；其餘是 spec、票與 log |

## 方法

- 依專案的 `.claude/skills/security-review/SKILL.md` 與 upstream 方法論進行，不使用 Claude 內建的同名指令。
- 三個 `harness-reviewer`，全程唯讀，Git 由 parent 擷取：
  - 一個找候選，不套用信心門檻，提出 11 個候選（SEC-01–SEC-11）。
  - 兩個分批獨立排除誤報：SEC-01–06 一批，SEC-07–11 一批。
- subagent 合計約 0.37M tokens。所有判定都靠閱讀程式碼推理（含 `node_modules` 裡 2.6.0 與 2.2.0 的 `dist/`、Vite 8.4.2），沒有執行任何重現，也沒有連網。
- 信任邊界：
  - repo 是公開的。
  - dev server 由 owner 與代其工作的 agent 在本機以 `pnpm dev` 啟動（沒有 `--host`），同一台機器的瀏覽器連線。
  - owner 瀏覽器開的任何網頁都不受信任，可能對 localhost 發請求。
  - 公開站只在 CI 用 allowlist 裡的 deck 建置，靜態提供。
  - npm 套件是第三方程式碼；票的 driver 由 owner 或 agent 在本機執行。

## 結果

**確認的 finding（本次 diff 新引入或新變得可達、越過信任邊界、HIGH/MEDIUM 且信心 ≥ 0.8）：0 個。**

**既有問題，值得 owner 注意：1 個（SEC-02，medium，信心 0.8，兩位 reviewer 對可利用性看法不同）。**

| 候選 | 位置 | 類別 | 初判 | 誤報排除的判定 |
|---|---|---|---|---|
| SEC-01 | `package.json:7`；`@open-slide/core` 2.6.0 `dist/update-*.js` 的 `isManagedCore()` | 開關可繞過（app 內更新） | low, 0.6 | **既有，收窄了**（pre_existing, low, 0.85）：不經 `pnpm dev`（例如 `pnpm exec open-slide dev`、`npx`）啟動時沒有 `OPEN_SLIDE_MANAGED_CORE`，`POST /__update-package` 會執行 `pnpm add @open-slide/core@latest`。2.2.0 的這條路徑不論怎麼啟動都開著，本 diff 把它收窄到只剩「不用 `pnpm dev`」。啟動方式屬受信任的設定；spec 已寫明此變數沒有文件，以書面規則（T3，在 T-0011）為退路。 |
| SEC-02 | 2.6.0 `dist/update-*.js:29-67`（`validateMutationRequest`）；Vite 8.4.2 CORS 預設 | 跨埠 CSRF（localhost） | medium, 0.55 | **既有**（pre_existing, medium, 0.8），見下節。 |
| SEC-03 | 2.6.0 `/__release-notes` | 不受開關控制的對外請求 | low, 0.65 | 不列入（info, 0.8）：2.6.0 才有，只在 owner 打開 What's new 時對 `open-slide.dev` 發請求；目標固定、URL 只收 https、文字以 React 渲染，沒有 SSRF 或 XSS；IP/UA 外洩屬隱私強化（exclusion 7）；spec 已列 out of scope。可選擇用 `OPEN_SLIDE_RELEASES_URL` 關掉，記入 ADR-0010。 |
| SEC-04 | 2.6.0 `cli/bin.js` 的 skills 漂移提示 | 未經審查改寫 agent 指令 | info, 0.45 | **既有**（pre_existing, info, 0.9）：2.2.0 有相同的 `Sync now? (Y/n)`，預設 Yes；需 owner 在終端機按 Enter。可選擇在 `dev` 加 `--no-skills-check`（流程強化）。 |
| SEC-05 | `package.json:14`（`^2.6.0`） | 開關語意依賴版本 | info, 0.35 | 不列入（info, 0.85）：B0 也是 caret；lockfile 釘在 2.6.0，CI 用 `--frozen-lockfile`；改成精確版本會違反 AC1；升級時重跑開關檢查已規劃在 T3。 |
| SEC-06 | 公開 build 含 `src/agent/provider.ts` | dev 程式碼進入公開站 | info, 0.5 | **誤報**（false_positive, 0.85）：內容是 npm 上公開的上游原始碼，沒有 secret、路徑或 deck 內容；公開站沒有 `/__agent` route。 |
| SEC-07 | 公開站 `/themes/fhsh-isiphs-universal` | 私有 deck id 出現 | info, 0.6 | **既有**（pre_existing, info, 0.85）：`themes/fhsh-isiphs-universal.md:53` 的文字，B0 就如此；owner 已在 S3 接受。 |
| SEC-08 | `driver.py`（以 f-string 組 `sh -c`） | 指令注入（本機 driver） | low, 0.3 | 不列入（low, 0.85）：可控輸入只有執行者自己給的 argv（precedent 3、12）；driver 是驗證用 harness（exclusion 11）。可改用 `shlex.quote`，屬品質改善。 |
| SEC-09 | `driver.py` 的 control run | 刻意開啟 update 的測試 | low, 0.3 | 不列入（low, 0.75）：control run 在 scratch copy 裡幾秒重現 B 的基線；driver 屬 exclusion 11。此判定中的一點與 SEC-02 的判定矛盾，見下節。 |
| SEC-10 | 本分支本機 commit 歷史 | 未遮蔽紀錄留在歷史 | info, 0.3 | 不列入（info, 0.6）：markdown 紀錄（exclusion 16）；講者資料來自已公開的 deck，worktree 清單只有本機路徑與分支名，沒有 secret。**更正**：用 squash merge 解決不了，push 到 GitHub 的 PR head commit 會留在 `refs/pull/N/head`；若要遮蔽，必須在第一次 push 前改寫分支歷史。這是 owner 的決定。 |
| SEC-11 | `pnpm-lock.yaml` | 新增與大版本升級的遞移依賴 | info, 0.3 | 不列入（info, 0.8）：新增的 `shipstyles@1.0.0`（無 dependencies）、`napi-windows-process-start-time@0.1.0`（`os: [win32]`、optional）、`@rolldown/binding-wasm32-wasi@1.4.0`（`cpu: [wasm32]`、optional）都來自 registry，有 sha512 integrity，沒有 tarball、git 或 file 來源；沒有新增直接依賴（Charter rule 4、AC1）。屬 exclusion 9。 |

### SEC-02：localhost 跨埠請求可能通過寫入防護（既有，上游）

- **候選 reviewer 與第一批誤報 reviewer 的看法（鏈成立）**：
  - Vite 8.4.2 的預設 CORS 放行任何埠的 `http://localhost`，preflight 會反射 `Access-Control-Request-Headers`，所以自帶 `X-Forwarded-Host` 的請求可以通過 preflight。
  - localhost 不同埠之間 `Sec-Fetch-Site` 是 `same-site`，不會被擋。
  - `validateMutationRequest` 優先採用 `x-forwarded-host` 組出 host，攻擊頁把它設成自己的 `localhost:<攻擊埠>`，就和 `Origin` 相等，於是放行。
  - 可觸及的寫入 route：`/__slides`、`/__edit`、`/__assets`、`/__folders`、`/__comments`、`/__design`、`/__notes`、`/__restart-server`。影響是刪改 deck（含公開 deck，下次 Release 會上線）、寫入 assets、重啟 server。
  - 前提：dev server 開著時，owner 的瀏覽器在 `http://localhost:<其他埠>` 開了攻擊者控制的頁面（例如用另一個本機 server 預覽不受信任的 HTML）。`127.0.0.1` 或 `*.localhost` 的 origin 會被判為 cross-site 擋下。
- **第二批誤報 reviewer 的看法（審 SEC-09 時順帶提到）**：`validateMutationRequest` 會拿 `Origin` 和 Host 比對，`localhost:<其他埠>` 的 Origin 不符就回 403。這個說法沒有處理 `X-Forwarded-Host` 被優先採用這一點。
- **兩邊都同意**：2.2.0 的 `validateMutationRequest` 是同一段程式，這些寫入 route 在 2.2.0 也都有，Vite 8.3.4 的 CORS 預設也一樣，所以不是本 diff 引入的。本 diff 反而封住了 2.6.0 兩個最嚴重的目標：`/__agent` 回 404（否則等同透過本機 Claude Code／Codex 執行任意程式），`/__update-package` 在 `pnpm dev` 下回 409。
- **parent 的判讀**：兩位 reviewer 的分歧在可利用性，依 `docs/agents/review.md` 交由 owner 裁決。依「本 diff 新引入」的報告門檻，兩種看法下它都不是本票的 finding。
- **建議**：
  - 向上游回報：本機 dev 情境不應信任 `X-Forwarded-*`。
  - `OpenSlideConfig` 目前只有 `base`、`slidesDir`、`themesDir`、`assetsDir`、`port`、`allowedHosts`、`locale`、`build`、`agent`，沒有 Vite `server.cors` 的設定（已讀 2.6.0 `dist/config-*.d.ts`），在不改框架的前提下 repo 端無法關掉，所以修正要另開 epic 評估或等上游。
  - 可以在 T3（AGENTS.md）或 ADR-0010 加一句提醒：dev server 開著時，不要在 localhost 的其他埠預覽不受信任的內容。這是 T-0011 的逐字文字範圍外，需要 spec 變更。
  - 若要把「可利用性」從推論變成實測，可以在 scratch copy 用 curl 帶偽造的 `Origin` 與 `X-Forwarded-Host` 打一個寫入 route，看回 403 還是 2xx。這次沒有做。

## 本 diff 的正面觀察

- `agent: { enabled: false }` 在伺服器端強制：除了 `/__agent/status`，`/__agent` 一律 404，ws broadcast 也不註冊 socket；只有改 config 才能重新打開，而改 config 要經過 review。
- `pnpm dev` 之下，update 開關會透過 fork 的 env 帶給子程序，restart（exit 52）後仍保留。
- DNS rebinding 被 Vite 的 host 檢查擋下（config 沒有覆寫 `allowedHosts`）。
- 公開 build 不註冊任何 dev route；CI 不設 `OPEN_SLIDE_MANAGED_CORE`，不受強制 base 影響。
- 同步進來的 `create-theme` skill 只拿掉 demo 的頁數上限，沒有危險指令。
- 驗證 driver 只用固定常數組 curl／grep 字串，filter 取自 B0 固定 commit 並有 cwd guard，例外時會清理 server、瀏覽器與 worktree，committed log 沒有發現 secret 或本機路徑。

## 排除的涵蓋範圍與限制

- 依方法論，DoS 與資源耗盡、缺少 hardening（SEC-03、SEC-04、SEC-05、SEC-08）、第三方依賴議題（SEC-11）、文件（SEC-10）、測試 harness（SEC-08、SEC-09）不列為 finding，但記錄在上表。
- 沒有做依賴掃描（無 `npm audit` 或連網），遞移依賴只做程式碼與 lockfile 推理。
- visual editor、asset manager、`/__restart-server` 本身，以及 `--host` 對外暴露，是 spec 明列的 out of scope；SEC-02 提到它們，只是因為它們是跨埠請求的目標。
- 這份報告只涵蓋 T-0010 的 diff，不代表整個專案安全。跨票的 chain analysis 在 epic close-out 進行；SEC-02 與 T-0011 的文字、ADR-0010 應一併納入。

## Owner 分類（2026-12-13）

提問：「SEC-02 要採用『記錄並轉成後續事項、不阻擋 T-0010』嗎？」選項包括：記錄並轉成後續事項、先實測再決定、視為阻擋。Owner 回答：「記錄並轉後續」。

- SEC-02 不阻擋 T-0010，以既有的上游問題記錄。
- 後續事項（都不在 T-0010 內進行）：
  1. 向上游回報「本機 dev 情境不應信任 `X-Forwarded-*`」。屬對外發布，執行前另外徵得 owner 同意。
  2. 在 epic 0008 close-out 的 chain analysis 一併評估 SEC-02，連同 T-0011 的文字與 ADR-0010。
  3. 是否在 AGENTS.md 或 ADR-0010 加上「dev server 開著時，不要在 localhost 其他埠預覽不受信任的內容」：需要 spec 變更（T-0011 是逐字文字），由 owner 另行決定。
  4. 若要把可利用性從推論變成實測，在 scratch copy 以 curl 偽造 `Origin` 與 `X-Forwarded-Host` 測一個寫入 route。
