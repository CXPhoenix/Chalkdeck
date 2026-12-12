# Round 2 — 0008-open-slide-2-6-upgrade

Spec version: spec.en.md 21534e83954b75403c1741ebbffcaf60006b76c5 / traceability.md 6c0e4f5d47007e4384e2f6aa516e73ccb47828a0 (revision 2)
Prompt: `review/prompt.md` replayed verbatim (blob e8f1f5224bd1cb5d3cfcf19d7752b2be7687b9b3); only the Git-scope line (HEAD `ba191b0`) and the `Spec version:` line changed. One `harness-reviewer` per axis, run in parallel. Reports condensed by the parent to one line per finding; no finding dropped. Round-2 IDs restart at `<axis>-1` and are unrelated to round 1's.

Totals: **P0 1**, P1 16, P2 58 (axis 1: 0 / 2 / 16; axis 2: 1 / 6 / 14; axis 3: 0 / 3 / 17; axis 4: 0 / 5 / 11).
Graded differently across axes: the P0 2-1 is the same issue as 3-1 and 4-5, both P1. Flagged for a P0 upgrade if confirmed: 1-2, 2-2, 3-2, 4-2 (the `127.0.0.1` harness).
Subagent tokens: about 0.86M (axis 1 0.22M, axis 2 0.19M, axis 3 0.23M, axis 4 0.22M).

## Parent verification (2026-12-12)

- `git hash-object` gives the two blobs above; the work tree outside this epic's spec directory is at B0 and clean.
- 2-1 / 3-1 / 4-5: upstream `app/components/agent/connect-view.tsx:44-53` renders the eyebrow `Agent`, the heading `Connect an agent` and a description before the disabled notice at `:57-58`. Confirmed: the panel does not show only the notice; M12's "shows exactly" and AC3's "shows only" are wrong. It does show no Connect button, provider card or input.
- 1-2 / 2-2 / 3-2 / 4-2: on the repository owner's machine `node -v` is v24.22.3 and `dns.lookup('localhost')` returns `::1` first (`[{"address":"::1","family":6},{"address":"127.0.0.1","family":4}]`). With no `server.host` set (upstream `vite/config.ts:151-155`), the dev server is expected to listen on `::1`, where `curl http://127.0.0.1:<port>` is refused. Confirmed as the condition the reviewers named for a P0 upgrade; the listen address itself was not measured, since no 2.6.0 dev server runs in this checkout.

## Axis 1 — Completeness

### P1
- **1-1** 沒有列限定整個 epic 的 diff 只能碰哪些路徑；allowlist、deploy workflow、`themes/`、`assets/`、`tsconfig.json` 等被改也不會 FAIL。建議 `git diff --name-only <B0>..HEAD` 必須是允許清單的子集。（高）
- **1-2** HTTP harness 寫死 `127.0.0.1`，dev server 預設聽 `localhost`，macOS 上常只綁 `::1`；M10、M11、M14–M16、M18、control run 可能連不上。（中）

### P2
- **1-3** spec 宣稱的副作用（首頁 New deck、comment mode、`current.json`）與 dev 首頁本身都沒有列。（高）
- **1-4** User story 1 點名的 letterbox 沒有列（非 16:9 viewport）。（高）
- **1-5** M32 只驗 stale banner；runtime render error 與首次載入就壞的 `SlideErrorScreen` 沒有列。（中）
- **1-6** 「Order of work」沒有驗收出口。（高）
- **1-7** B0 重定基準只重讀 T2–T5 的範圍，漏了整檔取代的 T1。（高）
- **1-8** M8 沒寫在 T3–T5 套用之後的 HEAD 上跑。（中）
- **1-9** T3 的複查少了 `POST /__agent/install`、dev base、UI 停用狀態。（中）
- **1-10** M4 失敗時（例如新 transitive 套件需 build 核准）沒有分支。（低）
- **1-11** transitive 套件與打包進 `dist/` 的第三方程式碼沒有紀錄（OQ-3 輸入）。（低至中）
- **1-12** public build 的首頁 `/` 與 present mode 沒有列。（中）
- **1-13** 已講過的 deck 沒有與 B0 比對外觀；`:has()` 驅動的常駐標籤退化不會 FAIL。（中）
- **1-14** `pnpm new:deck` 的 `--starter full`、`--no-design`、`--brand isip.hs` 沒有跑。（低至中）
- **1-15** M27 用 `grep -F` 搜非 ASCII 標題，若被轉義會空轉通過。（低）
- **1-16** 變數被 export 到 shell 時，`pnpm build` 的 base 會靜默變成 `/`，沒有列。（低）
- **1-17** scratch copy 的移除沒有驗收（`git worktree list`）。（高）
- **1-18** T1 的 `agent` 欄位沒有型別檢查出口。（低）

## Axis 2 — Verifiability

### P0
- **2-1** M12「shows exactly」與 AC3「shows only the disabled notice」照字面在 2.6.0 必定 FAIL：ConnectView 另外固定顯示 `Agent`、`Connect an agent` 與說明文字；T3、T4 也把錯誤描述寫進要逐字落地的文字。（高）

### P1
- **2-2** 同 1-2；且沒寫連線失敗算 FAIL 或不判定；修正會動到逐字的 T3、T4。若在 owner 機器上確認，建議升 P0。（中）
- **2-3** M30 的 `#os-print-root` 只在 `window.print()` 前後短暫存在，有頭 Chromium 的列印對話框會卡住 CDP；觀察手法與頁數來源沒寫。（中）
- **2-4** scratch copy 一份或多份、順序都沒定義；M24 的新 deck 或 public build 的 `rm -rf` 若先發生，M16 的 `git status` 必有輸出。（高）
- **2-5** console error 沒有觀察時間窗：M32 修好後未 reload 必留舊錯誤；`/__agent/sessions` 404 每次完整載入都會再發，「one message」是一種還是一則不清。（中高）
- **2-6** 「failed resource load」屬 CDP `Log.entryAdded`，不一定在工具的 console 輸出；harness 沒指定看 console 還是 network 清單。（中低）
- **2-7** M27 只做找不到的 grep，沒有陽性對照（先 grep 公開 deck 的標題證明找得到）。（缺對照高；實際轉義中低）

### P2
- **2-8** `Copy fix prompt` 只在 DEV 渲染，`PageCrashCard` 也沒有；public build 的「renders」只剩 console 判準。（中）
- **2-9** M5 在 `sync:skills` 之後立刻 `--dry-run` 必定 unchanged，是套套邏輯，也沒驗 commit 內容。（高）
- **2-10** M16 的「10 s later」鑑別力弱：install 非同步、timeout 300 s；latest 仍是 2.6.0 時 diff 為空。（中）
- **2-11** control run 事後執行，排除不了 M14 當下剛好斷網。（中）
- **2-12** T3 的 `open-slide dev` 不在 PATH、與 control run 指令不一致；保留的「After `pnpm up`」與新指令 `pnpm add` 對不上。（高）
- **2-13** 編輯器裡右鍵是整頁跳轉、Steps 一進頁就全顯示，「every reveal step is displayed once」與實際不符；M23 的判斷依據沒寫。（中高）
- **2-14** agent 按鈕只在寬度 ≥ 640px 出現；localStorage 殘留的 `activeId` 會造成不在排除名單的 404；沒固定 viewport 與乾淨 profile。（中）
- **2-15** public build 的 shell（Actions 用 `bash -eo pipefail`）沒指定；M4 接受 Node ≥ 22.13 卻標「CI's versions」。（中）
- **2-16** M29 的「at the ticket's HEAD」實際比的是工作目錄。（高／低衝擊）
- **2-17** 「Order of work」沒有列。（高）
- **2-18** M19 的「asset URLs」沒有列舉。（中）
- **2-19** M22 的 palette swatches 沒有數量或顏色基準。（中）
- **2-20** 英文介面設定存在各 origin 的 localStorage，不同 port 不共用。（中）
- **2-21** M3「resolves 2.6.0」的比對規則沒寫（lockfile 帶 peer 後綴）。（中／低衝擊）
- **2-22** M33 只檢查日期格式。（高／低衝擊）

## Axis 3 — Contract conflict

### P1
- **3-1** 同 2-1：「panel 只顯示停用訊息」與 upstream 不符；T3、T4 會寫進錯誤事實；R1 是依據不完整的描述裁示。（高）
- **3-2** 同 1-2；upstream 文件 `apps/web/content/docs/cli/dev.mdx:12,32` 寫預設是 `localhost`；upstream 自己的 skill 要打 127.0.0.1 時另加 `--host 127.0.0.1`。（中）
- **3-3** R3 的豁免寫「overrides … whichever stage-5 text epic 0006 lands」，範圍過大：0006 stage 5 還包含明確核准規則（A5、A6）與 owner 的 D1「做到完成不算核准」；ticket 屬 code 還是 documentation-only 也沒說。（中高）

### P2
- **3-4** T1 註解說只有 build 讀 base，`pnpm preview` 也讀（`cli/preview.ts:19`）。（高）
- **3-5** T3 保留的「After `pnpm up`」與新指令 `pnpm add` 不一致。（高）
- **3-6** T3 說每個升級 epic 都在 throwaway worktree 檢查，本 epic 的 M10、M18 卻沒標 S；T3 沒有 `--detach HEAD`、沒要求先 commit。（中）
- **3-7** T3 一邊要求只用 `pnpm dev`，一邊要求用 `open-slide dev` 跑 control，且與 control run 定義的指令不同。（中）
- **3-8** 同 1-7：B0 重定基準漏了 T1。（中）
- **3-9** T5 插在 ADR-0008 之後，若 0007 先落地會與 ADR-0009 順序衝突。（低）
- **3-10** T4 缺 `## Consequences`，也沒列被否決的方案。（中）
- **3-11** T4 把 harness 細節歸為 owner 決定，但 round-1 記錄它們是 parent fixes。（中）
- **3-12** 「outside the pipeline」與 ADR-0004 雙軌制不精確；真正風險是同時繞過兩軌。（中）
- **3-13** 「Two features let the repository change from the dev UI」暗示只有兩條寫入路徑；visual editor、assets 管理在 B0 前就能寫 deck 與全域 assets。（中）
- **3-14** 「owner chose publishing safety」沒有出處，理由較接近審查完整性，也沒記入 ADR。（中低）
- **3-15** 沒明寫豁免 AGENTS.md:58「Finish an epic」；epic 0002 的 T-0004、T-0005 也仍是 todo。（中）
- **3-16** R3 豁免沒說是否仍跑 `/implement`、是否高於該 skill 的 `/tdd` 與 coverage table 規定。（中）
- **3-17** 2.3.0–2.6.0 的 changelog 沒有 PDF export 修正，只有 PPTX。（中）
- **3-18** `supervision.ts:2` 只是常數，不足以證明變數給桌面 app 用；證據在 `apps/desktop/src/main/server.ts:178` 與 `update.ts:346`；桌面 app 跑的是自帶的 core。（高）
- **3-19** T3 沒提一鍵更新還會跑 `sync:skills` 並重啟。（高）
- **3-20** (a) new-deck skill「已在跑就不重啟」與 spec「重啟正在跑的 dev server」衝突；(b) grill.md:17 的 2.5.0 事實未標註有誤；(c) Charter rule 3、5 的解讀沒寫進 T4。（低／高／低）

## Axis 4 — Red team

### P1
- **4-1** M12 在工作 checkout 打開 panel；agent 開關若失效，`autoConnect()` 會對有 CLI 的 provider 送 `POST /__agent/install`，在 ticket 分支 `pnpm add -D <sdk>`；M21–M23、M30 同理。應標 S 或規定先通過 M10、M11、M14–M16。（高；以開關失效為前提）
- **4-2** 同 1-2；照字面跑不起來時最省事的繞法是 `pnpm dev --host`，把 dev server 開到教室 LAN，而 `/__update-package`、`/__slides` DELETE 只靠 Origin 判斷。（中）
- **4-3** 「重新啟動」沒定義：supervisor 的環境變數在啟動時固定；從 UI 或 `r` 鍵重啟不會套用 T2／T1；舊 checkout 的 2.2.0 supervisor 在 pull 之後重啟會以 2.6.0 重生且沒有變數。（中）
- **4-4** 破壞性的 scratch 步驟（filter 的 `rm -rf`、control run）沒有 cwd 防護；agent 工具每次呼叫會重設 cwd，可能刪掉工作 checkout 的私有 deck 與 untracked 媒體檔。（中）
- **4-5** 同 2-1；「shows exactly」會重演 round 1 推向 patch 框架或放寬判準的壓力。（中）

### P2
- **4-6** 兩次升級之間 agent 開關失效不會被發現（`?? true`、設定檔改名或刪行）；建議 verifier 檢查 T1、T2。（中）
- **4-7** 若把變數 export 到 shell，build／preview 忽略 `OSD_BASE`、control run 永遠 null、其他專案也失去更新檢查；T1 註解漏了 preview。（中）
- **4-8** 公開站 `/themes/fhsh-isiphs-universal` 會顯示 `slides/fhsh-isiphs-demo/index.tsx`；`slides/.folders.json` 會打包進公開 bundle；R4 只同意加檢查，沒裁定公開 `/themes` 是預期行為。（高／中）
- **4-9** T3 的 agent 檢查沒有對照組，也沒要求盤點新的寫入路由。（中低）
- **4-10** T3 的 throwaway worktree 沒有 `--detach`、沒要求移除；agent 可能 `--force` 讓兩個 worktree 指向同一分支。（中）
- **4-11** T3 的 control run 沒有 `env -u`、沒限定只用 HTTP、沒說「proves nothing」之後能否落地。（中）
- **4-12** 殘留 `activeId` 造成 `/__agent/sessions/<id>` 404，不在排除名單；建議全新 profile、M12 後關 dock。（低）
- **4-13** What's new dialog 會把上游遠端內容送進驗證 agent 的 context（prompt injection 入口），也可能遮住頁面。（低）
- **4-14** transitive 依賴變動沒人審，且會在持有 `pages: write` 的 deploy job 執行。（中）
- **4-15** T3 保留「After `pnpm up`」，暗示 `pnpm up` 仍是合法升級方式。（中）
- **4-16** ADR-0010 可能被援引為跳過 red step 的先例。（低）

## Intended consequences recorded by axis 4

dev base 固定為 `/`；`/__agent/status` 回 200 且 disabled，其他 `/__agent/*` 回 404，每個 deck 頁一次 `/__agent/sessions` 404；panel 可開但只有停用狀態（R1）；首頁 agent New deck 與 comment mode 的 agent 動作消失；`/__update-check` 回 null、`/__update-package` 回 409；update 開關失效仍可落地（grill Q3）；公開 deck 多了 `/s/<id>/embed`；不支援 Windows。

## Owner rulings (2026-12-12)

Put to the repository owner through the question tool; the owner's choices are quoted. S1–S3 are rulings; S4 below is not.

- **S1 — 2-1 is P1** (with 3-1, 4-5). The error is in the wording, not in what 2.6.0 can do: the
  panel holds the disabled notice and no Connect button, provider card or message input. Owner:
  "Downgrade to P1, fix in rev 3 (Recommended)". Revision 3 rewrites M12 and AC3 to that, and
  corrects the same claim in T3 and T4. R1 stands on the corrected description.
- **S2 — the `127.0.0.1` harness is P1** (1-2, 2-2, 3-2, 4-2). Owner: "Treat as P1, switch to
  localhost in rev 3 (Recommended)". The HTTP harness targets `http://localhost:<port>`, which
  upstream's loopback check accepts for both `::1` and `127.0.0.1`, and `--host` without an
  address is forbidden for these checks.
- **S3 — the public `/themes` page is intended** (4-8). Owner: "Accept as intended
  (Recommended)". The theme page shows the path `slides/fhsh-isiphs-demo/index.tsx` and no deck
  content, as at B0; revision 3 records this as the owner's ruling rather than the author's.
## Parent proposal, confirmed by the owner

- **S4 — revision 3, no third round.** As in epics 0005 and 0006 (their Ruling S4): revision 3
  applies S1–S3 and the parent fixes, is self-checked, and is not reviewed again. With S1 and S2 no
  P0 remains, so the stage-3 gate is met. `spec.zh-TW.md` is produced from revision 3 for the
  owner's audit; tickets wait for R2 (epic 0006's T-0009 on `main`).

Owner's confirmation of S4: "Confirm S4" (2026-12-12, after S1–S3).

Revision 3 handles the remaining P1s as parent fixes and lists the disposition of every round-2
finding in `traceability.md`.
