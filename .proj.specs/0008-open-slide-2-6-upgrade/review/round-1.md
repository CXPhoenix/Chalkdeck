# Round 1 — 0008-open-slide-2-6-upgrade

Spec version: spec.en.md aaeaac726a161dba69ae5302332988721440b76e / traceability.md 4322f4798e5c370f4f821dd52e6c2980b4e1bd49
Prompt: `review/prompt.md` (frozen, blob e8f1f5224bd1cb5d3cfcf19d7752b2be7687b9b3, commit ffff5f7). One `harness-reviewer` per axis, run in parallel. Reports recorded as returned, condensed by the parent to one line per finding; no finding dropped. Axis 2 numbered its findings `V2-n` and axis 4 `R4-n`; they are recorded here as `2-n` and `4-n`.

Totals, counted by the parent from the IDs: **P0 6**, P1 20, P2 47 (axis 1: 2 / 5 / 12; axis 2: 3 / 7 / 10; axis 3: 0 / 4 / 16; axis 4: 1 / 4 / 9). The six P0s are three distinct problems: A (1-1, 2-1, 4-1), B (2-2; 4-2 graded P1, P0 if a network 404 counts), C (1-2, 2-3).
Subagent tokens: about 0.80M (axis 1 0.22M, axis 2 0.16M, axis 3 0.24M, axis 4 0.18M).

## Parent verification (2026-12-12)

Upstream paths are under `packages/core/src/` of the `@open-slide/core@2.6.0` checkout.

- A: `app/components/agent/agent-dock.tsx:13` hides the toggle only under `import.meta.env.PROD`; `app/routes/slide.tsx:906` renders it in DEV without reading `enabled`; `:473-474` binds `A` to `toggleAgent()`; `app/components/agent/connect-view.tsx:57-58` shows `t.agent.disabled` when disabled. Confirmed.
- B: `app/lib/agent/use-agent.ts:104` sets `available = import.meta.env.DEV && …`; `loadSessions` (`:316-321`) fetches `/__agent/sessions`, gated only by `available`; `vite/routes/agent.ts:240` answers 404 when disabled. Confirmed that every deck page in dev issues a request that returns 404; whether the verifying browser tool logs it as a console error is not checked.
- C: `themes/fhsh-isiphs-universal.md:53` contains `slides/fhsh-isiphs-demo/index.tsx`. Confirmed.
- 3-5: upstream `packages/core/CHANGELOG.md:465` (#230, 1.12.0) adds the one-click update; B0's installed 2.2.0 has `dist/update-CPBitJQq.js` with the `/__update-package` route. Confirmed: the spec's "one-click update (2.5.0)" is wrong.
- 3-6: upstream `apps/web/content/docs/core-feature/agent.mdx:45-46` documents `agent: { enabled: false }`. Confirmed: the spec's "the README does not mention it" / "Neither switch is in upstream's README" misleads; the agent switch is documented, the update switch is not.
- 3-2: `.proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md:5` is `status: todo`. Confirmed.

## Axis 1 — Completeness

### P0
- **1-1** M12「看不到 agent panel」在 2.6.0 做不到：deck 頁的切換鈕、`A` 鍵、窄工具列選單、command menu 都能打開 panel，只顯示 disabled 訊息；矩陣缺「已停用但 panel 可開」一列。（高）
- **1-2** `themes/fhsh-isiphs-universal.md:53` 含 `slides/fhsh-isiphs-demo/index.tsx`，主題 body 會打包進 build；M27 只接受「無 match」或「來自 dependency」，照字面 AC7 必定 FAIL。（中高）

### P1
- **1-3** 開關打開時 dev 會忽略 `config.base`（`vite/config.ts:75`）；缺 {dev × base × 設了 `OSD_BASE`} 一列，B0 的 config 註解與 `docs/deploy-and-google-sites.md:59` 會誤導。（高）
- **1-4** T3 留給後續 epic 的複查少了 control run、scratch copy、UI 與 base 檢查，也沒寫 agent 開關失效的退路。（高）
- **1-5** CLI／CI surface 沒分類、沒寫 harness；M4「CI install」只能靠 release 或會部署的 workflow_dispatch 跑。（高）
- **1-6** Export（PDF／HTML／PPTX）完全沒覆蓋，但 Google Sites 路線 A 依賴 Export as PDF，User story 1 也把 export 修正列為目的。（中）
- **1-7** control run 不帶開關，install 路由與更新卡片都可用；self-check 沒把 M15 列進 scratch copy 規則。（中）

### P2
- **1-8** `/__release-notes`、What's new、`POST /__restart-server`、command menu 與 dialog 的更新入口都沒進矩陣；M17 只查 sidebar 卡片。（中）
- **1-9** 已講過的公開 deck 的 Steps 逐步揭露、transition、letterbox、fade 在 present 與 embed 下沒驗；M23 沒指定 deck。（中）
- **1-10** M29「every existing deck」與 AC9「no file under `slides/`」範圍不一致；`slides/.folders.json` 會被打包，可能在驗證時被 dev UI 寫入。（高）
- **1-11** Themes gallery 2.6.0 新功能（palette、filmstrip、Copy prompt）與 public build 的 `/themes` 沒覆蓋。（中）
- **1-12** lockfile 其他直接依賴、`pnpm-workspace.yaml` 的 `allowBuilds`、新增 transitive 套件（OQ-3）沒有邊界。（低至中）
- **1-13** 上游 `packages/core/` 沒有 LICENSE、`files` 也沒列；tarball 內是否有 LICENSE 不確定，M7 沒處理不存在的情況。（低）
- **1-14** 停用 agent 的副作用（首頁 New deck 消失、comment mode 的 agent 套用隱藏）與 `@slide-comment`→apply-comments、`current.json` 流程沒有回歸檢查。（中）
- **1-15** 非 loopback／`--host`、public build 的 DesktopBridge、dev 下私有 deck 的 embed 沒有列。（中）
- **1-16** T2 的 POSIX 環境變數寫法在 Windows 失敗；本機 Node 版本沒有約束。（低）
- **1-17** M25–M27 用 `pnpm preview`；GitHub Pages 上 embed 深層連結靠 404.html fallback，沒有列。（中）
- **1-18** `README.md:53-67`、`docs/deploy-and-google-sites.md:85-91`、config 的 base 註解等描述相關行為的文件，沒說要維持或更新。（中）
- **1-19** User story 1 的錯誤面板（2.4.1 #629）沒有驗收列。（中）

## Axis 2 — Verifiability

### P0
- **2-1** 同 1-1：M12「no control opens it」在 deck 頁必定 FAIL；spec.en.md:65「not only hidden in the UI」暗示 UI 會隱藏，與事實不符。（高）
- **2-2** T1 之下每個 deck 頁都會 `GET /__agent/sessions` 得 404（M11 期望的結果）；M21「console has no error」沒定義範圍與基準線，AC3 與 AC6 互斥或需詮釋。（404 高；是否記為 console error 中）
- **2-3** M27 的例外「shown to come from a dependency」沒有判定方法，搜尋方法也未定義；AC7「no text from them」與 M27 只搜 id 不一致。（中）

### P1
- **2-4** M17 不論開關是否生效都會 PASS：npm latest 就是 2.6.0，卡片本來就不會出現；沒有對照組。（高）
- **2-5** M4「CI install」照字面無法安全執行（只有 release／dispatch 觸發且會部署）；只寫 Node 22，沒寫 minor 與 pnpm 版本。（高）
- **2-6** 本機重現 public build 的程序沒寫；在 ticket worktree 跑篩選會刪 `slides/`，與 AC9 衝突。（高）
- **2-7** M11「any other `/__agent/...` request」是全稱量詞；`POST /__agent/install` 在開關失效時會安裝 SDK，卻沒列入 scratch copy。（高）
- **2-8** T3 的複查缺 control run、scratch copy、loopback 前提，也沒寫 agent 開關失效的處理。（高）
- **2-9** CI 設的 `OSD_BASE: /` 與預設相同，M19 的 set／unset 分辨不出差異；觀察方法沒寫，應改用非根值。（高）
- **2-10** `^2.6.0` 加上 `pnpm up`，遇到 2.6.x／2.7 就不會解析到 2.6.0，與 M3、M5、M7 綁定 2.6.0 衝突。（中）

### P2
- **2-11** control run 的埠號、先後、shell 已 export 開關、control 回 null 時的判定、在 ticket worktree 跑的風險都沒寫。（中）
- **2-12** 開關失效時 install 非同步並先回 200，「unchanged」的比對時點與方法沒寫；scratch copy 需要 T1、T2 先 commit。（中）
- **2-13** 「renders」、「every page」是否含 step、M23 哪份 deck、M12 哪一頁都沒定義。（中）
- **2-14** M5「equal to upstream」的判定方法沒寫；`pnpm sync:skills --dry-run` 顯示 5 個 unchanged 可行。（高）
- **2-15** spec 說「B0 skill and license guidance kept verbatim」，T3 卻改了「To pull the latest versions:」；檔尾換行與 T1 前空行未指定。（高）
- **2-16** self-check 的 surface 分類有誤或缺漏；HTTP harness 未定義（`workflow.md:160-168`）。（中）
- **2-17** AC9 的比對基準與 untracked 是否計入未寫。（中）
- **2-18** M26 接受「a loader」，與「仍在載入」分不出來，等待時間未定。（低）
- **2-19** M10 的 body 還有 `packageManager: ''`，部分或完全比對未定義。（低）
- **2-20** 2.6.0 tarball 是否含 LICENSE 無法從原始碼確認，缺席時 AC2 未定義。（低）

## Axis 3 — Contract conflict

### P1
- **3-1** T3 的複查與 spec 自己的檢查規則矛盾（control run、scratch copy、不帶 Origin、loopback）；後續 agent 照字面可能在真 checkout 觸發安裝或得到假 PASS。（高）
- **3-2** epic 0006 的 T-0009 仍是 `todo`，違反 AGENTS.md:58「Finish an epic」；兩個 epic 都改 AGENTS.md，AC8 的比對基準與 0008 ticket 走哪一版 stage 5 取決於誰先落地。（中高）
- **3-3** spec 說「no unit seam」，卻沒宣告 hard rule 2 與 stage 5 `/tdd` 如何套用或豁免；ADR-0006 不適用。（中）
- **3-4** 非瀏覽器 harness（HTTP 對 dev server、CLI、檔案比對）沒記成 ADR 或 OQ（`workflow.md:160-168`）。（中）

### P2
- **3-5** 「一鍵更新是 2.5.0 新增」錯誤：1.12.0 #230 就已存在，B0 的 2.2.0 已有；2.5.0 只是改版成卡片。（高）
- **3-6** agent 開關有官方文件（`agent.mdx:45-46`）；spec 說 README 沒提、兩個開關一樣脆弱，誤導。（高）
- **3-7** 同 2-15：spec 說逐字保留，T3 改了一句。（高）
- **3-8** T1 保留的 base 註解在 T2 之下會誤導（dev 忽略 `config.base`），只寫在 spec 正文。（高）
- **3-9** 同 2-10；另 T3「crosses major versions」斷定語氣與 spec「can cross」不一致。（中）
- **3-10** deck 內容工作本來就可不走完整 pipeline；「outside the pipeline」不精確，也沒交代犧牲 Charter 排第一的撰寫速度。（中）
- **3-11** 升級會改變已講過公開 deck 的執行時呈現；spec 應明說 Charter rule 3／5 只管檔案。（中）
- **3-12** 沒交代 OQ-1 是否擋 managed skills 的內容替換。（低至中）
- **3-13** 同 2-8：T3 只寫 update 開關失效的退路。（中）
- **3-14** prior art 寫「epic 0005 and 0006 tickets record verifier output」，但 T-0009 仍是 todo、沒有 verifier 輸出。（高）
- **3-15** 「local main 落後」列為範圍外，但沒要求 ticket 從 B0（origin/main）開出。（中）
- **3-16** 括號寫 `/agent-browser` 可能被讀成唯一工具；workflow 允許等效原生瀏覽器工具。（低）
- **3-17** T1 註解綁定「2.6.0」，下次升級後過時；T3 寫的是「as shipped」。（低）
- **3-18** 「non-public deck」與 glossary 用語不一；spec.en.md:17「The author wants」應為 Repository owner。（低）
- **3-19** POSIX 環境變數寫法在 Windows 失敗；改用 cross-env 又違反 Charter rule 4，spec 沒說明。（低至中）
- **3-20** 沒論證使用桌面 app 專用開關是否仍算「as shipped」。（低）

## Axis 4 — Red team

### P0
- **4-1** 同 1-1／2-1；另外 implementer 可能為了讓 M12 通過去 patch 框架或放寬判準；disabled 訊息會告訴讀者去哪個檔案重新開啟。（高）

### P1
- **4-2** 同 2-2；附帶風險：verifier 建立「忽略 404」白名單後會遮掉真正的載入錯誤。網路 404 若算 console error 則為 P0。（中）
- **4-3** 同 3-1 的 scratch copy 部分：T3 要後續 epic 打 `POST /__update-package` 卻沒限定 scratch copy；開關失效時會在工作 checkout 安裝並重啟。（高）
- **4-4** 同 3-1 的 fail-open 部分：`latest: null` 沒對照、`/__agent/status` 非 loopback 一律 disabled、T3 沒查其他 `/__agent` 路由。（高）
- **4-5** control run 在 ticket worktree 執行時，若 npm latest 已高於 2.6.0，UI 會出現更新入口，一點就改寫 ticket 分支；建議限定 scratch copy 且只打 HTTP。（中高）

### P2
- **4-6** 開關只在 `scripts.dev`；`pnpm exec open-slide dev`、`npx`、IDE 都不帶；T3 沒規定 dev server 只能用 `pnpm dev` 啟動。（中）
- **4-7** 過渡期：先 install 2.6.0 再寫 T1／T2 的空窗、config 只在啟動時載入需重啟、既有分支的 checkout 若裝了 2.3+ 會開著兩個功能。（中低）
- **4-8** `/__release-notes` 不受開關影響會抓遠端內容；`/__restart-server` 不帶 Origin 即可重啟。（高／衝擊低）
- **4-9** `--host` 時 `/__slides` 的 POST／DELETE、`/__restart-server` 只靠 Origin 判斷，教室 LAN 可建立或刪除 deck；部分可能在 2.2.0 已存在。tunnel 會讓遠端流量變 loopback，正好支持 T1。（中低）
- **4-10** `pnpm-workspace.yaml` 與 transitive 依賴沒被 AC 凍結；implementer 可能加 `allowBuilds` 讓 install 通過。（低）
- **4-11** public build 有 `/themes`（`showSlideBrowser` 預設 true）、theme md body 打包、`.folders.json` 可能烤入非公開 deck id；spec 沒決定公開 `/themes` 是否預期。（中）
- **4-12** 同 2-3、1-2：M27 例外可被投機使用。（中）
- **4-13** 同 1-4、3-13：`agent.enabled` 本身 fail open（`?? true`），T3 沒有 agent 開關失效的退路。（中）
- **4-14** 用 open-slide 桌面 app 開這個 repo 時，app 自己更新 core，「只能透過 epic 升級」守不住；T3 沒說不要用桌面 app。（低）

## Intended consequences recorded by axis 4

dev base 固定為 `/`；`/__agent/status` 回 200 而其他 `/__agent/*` 回 404；`POST /__update-package` 回 409；disabled 時 panel 顯示停用訊息（與 M12 衝突，見 A）；公開 deck 多一條 `/s/<id>/embed`；agent 開關也封掉 tunnel 造成的 loopback 路徑。

## Owner rulings (2026-12-12)

Questions put through the question tool; the owner's choices are quoted.

- **R1 — A (1-1, 2-1, 4-1).** Accept "the panel opens but shows only the disabled notice, with no
  provider card, Connect button or composer, and no session can start" as disabled.
  Owner: "接受 (Recommended)". M12 is rewritten to that observable condition; no framework change.
- **R2 — 3-2.** Finish epic 0006 first. Owner: "先完成 0006 (Recommended)". Tickets for 0008 open
  only after T-0009 lands on `main`; the spec is rebased onto that `main` and B0 moves with it.
- **R3 — 3-3.** The spec states the test-gate exemption explicitly. Owner: "spec 明寫豁免
  (Recommended)". The test plan table is still approved by the owner but lists HTTP, browser and
  CLI checks; there is no red step; the coverage report table is replaced by a table of measured
  results.
- **R4 — 1-6, 4-11, 1-19.** Add all three to scope. Owner: "Export as PDF 冒煙測試,公開站 /themes
  檢查,錯誤面板驗證".

## Parent fixes for revision 2 (not owner rulings)

B (2-2, 4-2): limit the console check to JS errors and page exceptions, with the known
`/__agent/sessions` 404 listed in a baseline. C (1-2, 2-3, 4-12): replace the id search with a
filtered-checkout check plus a search for deck-specific content strings. T3's re-check (1-4, 2-8,
3-1, 3-13, 4-3, 4-4, 4-13): control run, loopback, scratch copy, agent-switch fallback. Version pin
(2-10, 3-9), CI and public-build procedure (2-5, 2-6, 1-5), non-root base (2-9, 1-3, 3-8), M17
(2-4), control run in a scratch copy (1-7, 4-5, 2-11), factual corrections (3-5, 3-6, 3-7, 3-14).
Every other P1 and P2 is either folded into these or recorded below the revision's self-check with
its disposition.
