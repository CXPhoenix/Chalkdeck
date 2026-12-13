---
synced_from: spec.en.md
synced_from_sha: 1cf16800b44a68217bc2b39f75333620659ca6b0
---

# Spec 0008：升級 open-slide 至 2.6.0，並關閉 agent panel 與 app 內更新

本文件是 `spec.en.md` revision 6 的稽核用翻譯，以英文版為準。發現錯誤時，先改英文版，再重新產生這份翻譯。

本 spec 不重複的內容放在 `traceability.md`：

- **定義**：B0、upstream、managed skills、私有 deck（private deck）、deck 標題、scratch copy 與其分組、dev server 與重啟、control run、HTTP 與瀏覽器 harness、console error、renders、walk a deck、switch gate、public build、兩個開關、允許路徑。
- **目標文字**：T1–T5，全部逐字寫出。
- **矩陣** M1–M37 與**自審表**。

repo 擁有者的回答原文記在 `grill.md`；第 3 階段的裁決記在 `review/round-1.md`（R1–R4）與 `review/round-2.md`（S1–S4）。

Revision 3 套用 S1–S3 與第 2 輪的 parent 修正。依 S4，本版自審後不再送審；`traceability.md` 末尾列出第 1、2 輪每項 finding 的處置。

Revision 4 套用 2026-12-12 的 stage 4 裁決：本 epic 分兩張票落地，只含 T3、T4、T5 的那張是純文件票。與 revision 3 相同，本版自審後不再送審；裁決記在 `traceability.md` 的「Stage-4 ruling」一節。

Revision 5、6 不改本文件的任何 AC。它們在 `traceability.md` 記錄 T-0010 執行中（2026-12-13）的三項裁決：console error 規則新增一項排除，針對一則 React 開發模式警告，每次全新導覽最多排除一則，經由 Renders 影響 AC6、AC7；M8、M34 最後在已 commit 的 HEAD 上跑；票上修訂過的檢查以 commit 中的文字取得核准。

## 問題陳述

repo 目前用的是 `@open-slide/core` 2.2.0，上游已出到 2.6.0。repo 擁有者想要這之間的修正與編輯器改善：編譯和 render 錯誤改成顯示在頁面上而不是一片空白、PPTX 匯出修正、present mode 的黑色 letterbox，以及改版後、theme demo 不再限頁數的 Themes gallery。

有兩個功能可以不靠其他工具、不經審查，就從 dev UI 改動 repo：

- **agent panel（2.3.0）**：執行本機的 Claude Code 或 Codex，可以編輯任何檔案；權限模式由瀏覽器自己選，預設是 Auto（2.4.0）。
- **一鍵更新**：1.12.0 就有，2.5.0 改版。它會執行 `pnpm add @open-slide/core@latest`（可能跨主版本），接著同步 managed skills 並重啟 dev server。

2.2.0 兩者都無法關閉；2.6.0 對 panel 有一個有文件的設定，對更新則只有一個沒文件的環境變數。dev UI 的 visual editor 和 asset manager 也會寫檔，但它們在 2.2.0 之前就存在、只照操作者的選擇動作，不在本 epic 範圍內。

## 解法

升到 `^2.6.0`，lockfile 鎖在 2.6.0，並拉入對應的 managed skills。用 open-slide 有文件的 `agent.enabled` 選項關掉 agent panel。只在 `dev` script 上加 `OPEN_SLIDE_MANAGED_CORE` 變數，擋掉 app 內更新。把兩個設定、「open-slide 只能透過 epic 升級」的規則、重啟規則，以及之後每次升級都要跑的複查寫進 `AGENTS.md`；把決策、後果和驗證 harness 記進 ADR-0010。最後驗證安裝、build、每份 deck、首頁、theme、PDF 匯出、錯誤面板、兩個開關，以及 public build 只提供公開 deck。

## User Stories

1. 身為 repo 擁有者，我要 deck 跑在 open-slide 2.6.0 上，才能用到它的錯誤顯示、匯出修正和 theme gallery。
2. 身為 repo 擁有者，我要 managed skills 跟 2.6.0 一致，讓 agent 依照實際在跑的框架撰寫。
3. 身為 repo 擁有者，我要 app 內的 agent panel 無法動作，讓任何 agent 都不能不經兩條軌道要求的審查，就從 dev UI 改動 repo。
4. 身為 repo 擁有者，我要 dev UI 無法升級 open-slide，讓每次升級都經過審查。
5. 身為 repo 擁有者，我要兩個設定的理由寫在 agent 會讀的地方，避免之後的 epic 不小心拿掉。
6. 身為執行後續升級 epic 的 agent，我要一套安全、有對照組的複查，確認兩個設定仍有效，在抓到上游悄悄改動的同時，不會觸發這些設定要防止的事。
7. 身為 repo 擁有者，我要 public build（含 embed player）只提供公開 deck，讓 allowlist 仍是 deck 對外可見的唯一途徑。

## 實作決策

- **依賴。** `@open-slide/core` 從 `^2.2.0` 改為 `^2.6.0`，lockfile 解析為 2.6.0，用 `pnpm add @open-slide/core@2.6.0` 產生，不用 `pnpm up`（T2）。其他依賴與 workspace 設定都不變（Charter rule 4）。上游要求 Node `^20.19.0 || >=22.12.0`；CI 用 pnpm 11 搭 Node 22。安裝時若出現 ignored build scripts 警告，ticket 就停下來交給 repo 擁有者（M4）。
- **Managed skills。** `pnpm sync:skills` 依上游出貨的內容改寫五個 managed skills。名稱集合不變，所以 `THIRD_PARTY_NOTICES.md` 的 open-slide 條目維持不變，但仍要通過 `AGENTS.md` 既有的授權檢查。這些是原樣 vendor 的檔案，不是在這裡做的修改，所以 OQ-1 不適用。
- **Agent panel。** `open-slide.config.ts` 加上 `agent: { enabled: false }`（T1）。這是上游有文件、並在 dev server 端強制的設定：`/__agent/status` 回報停用，其他 `/__agent` 路由一律回 404。deck 頁仍提供 panel；打開後顯示固定的標題、說明和停用訊息，沒有 provider card、Connect 按鈕或訊息輸入框。repo 擁有者接受這樣算「已關閉」（R1、S1）。
  - 預期中的副作用：首頁的 agent「New deck」入口和 comment mode 的 agent 動作會消失；`pnpm new:deck` 與 `apply-comments` skill 仍可用。
  - 代價是撰寫速度，而 Charter 把它排第一；擁有者選擇不讓未經審查的變更進入 repo（`grill.md` Q2）。
  - 否決的方案：每個瀏覽器自選 Supervised（無法強制）；在專案 Claude 設定擋 bypass 模式（Auto 和 Accept edits 仍可用，還會限制擁有者自己的 session）；patch 框架（Charter rule 4）。
- **App 內更新。** `dev` script 改為 `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev`（T2）。設定出貨套件會讀的環境變數屬於設定，不是修改套件，所以 Charter rule 4 成立。這個變數由 open-slide 桌面 app 設定、沒有文件，所以寫下的規則是後備。它也會讓帶著它執行的任何指令把 base 固定成 `/`；只有 `dev` 帶著它，所以 `build` 和 `preview` 仍讀 `OSD_BASE`，T1 的註解和 T3 也說明不要 export 這個變數。`dev` script 需要 POSIX shell；repo 擁有者用的是 macOS。
- **工作順序。** T1、T2 與 lockfile 變更放在同一個 commit（M35），而且要在第一次以 2.6.0 跑 `pnpm dev` 之前完成；已在跑的 dev server 都要重啟，因為 open-slide 只在行程啟動時讀 `package.json` 的 script 和它的 config。T3 對每個 checkout 都寫了同樣的重啟規則。
- **文件。** `AGENTS.md` 的 `### Updating open-slide skills` 改為 `### Updating open-slide`（T3），內容包括：
  - 「只能透過 epic 升級」的規則、每個設定存在的理由；
  - 如何啟動與重啟 dev server、不要用桌面 app 開這個 repo；
  - 安裝指令；B0 的 drift 段落逐字保留，授權段落則只把 `pnpm up` 換成 `pnpm add`；
  - 之後每次升級都要跑的複查與其後備做法。
  
  ADR-0010（T4，由 T5 加入索引）記錄兩個決策、否決的方案、後果與 harness；0009 保留給 epic 0007。
- **公開站的 embed player 與 Themes。** 兩者都不變。embed 路由只顯示 build 裡有的 deck，而 public build 在 `pnpm build` 之前就移除私有 deck。公開站也提供 `/themes`，B0 時就是如此；theme 頁會顯示 `slides/fhsh-isiphs-demo/index.tsx` 這個路徑但沒有 deck 內容，repo 擁有者接受這一點（S3、M31）。
- **Charter rule 3 與 5** 解讀為規範 deck 的檔案。這次升級會改變 deck 執行時的呈現（present mode 淡入淡出、letterbox）；M21、M23 確認已講過的 deck 仍能正常運作，`slides/` 底下沒有任何檔案變更，T4 也記錄這個解讀。

## 測試決策

- **本 epic 覆寫 red step 與 coverage report table（owner 裁決 R3）。**
  - 行為屬於依賴，只由兩個檔案設定，沒有 unit seam，也就沒有 red step。含 T1、T2 的那張票是 code ticket；只含 T3、T4、T5 的那張票是純文件票（`docs_only: true`、`verbatim: true`），照核准的驗收 checklist 執行，不適用這項覆寫（stage 4 裁決）。
  - hard rule 2、workflow stage 5 和 `/implement` 的其餘規定照常適用於 code ticket，包括 epic 0006 屆時落地的內容：test plan table 要由 repo 擁有者核准，並依這些規則記錄核准，才能跑第一個檢查；表中列出矩陣列、surface、harness 與預期結果。
  - 以跑完列出的檢查取代 red → green 循環；以「實測結果表」（每列一行）取代 coverage report table。
  - 這項覆寫只適用於本 epic 的 code ticket，不構成先例（T4）。
- 每個檢查都在矩陣指定的 surface 上跑：檔案、Git、CLI、對 dev server 的 HTTP，或瀏覽器。harness 定義在 `traceability.md`，並記錄在 T4。
- `latest: null` 只有夾在兩次有效 control run 之間才算數；私有 deck 標題的搜尋只有在公開 deck 標題搜尋成功時才算數。開關失效時可能安裝套件或刪檔的檢查，都在各自的 scratch copy 裡跑，並帶 cwd 防護；工作 checkout 裡的瀏覽器檢查要等 switch gate 通過。
- 回歸：`python3 scripts/verify-project.py` 和 `scripts/` 的 unit test 在最終 HEAD 上通過（M8）。
- 先例：epic 0004、0005 把 verifier 輸出和手動檢查記在 ticket 的 Comments；本 epic 用同樣方式記錄實測結果。

## 驗收條件

- **AC1.** `package.json` 符合 T2，其他內容都不變；lockfile 把 `@open-slide/core` 解析為 2.6.0，其他直接依賴與 B0 相同；`pnpm-workspace.yaml` 不變；在 scratch copy 裡，以 pnpm 11 和 Node 22.13 或之後的 22.x 執行 `pnpm install --frozen-lockfile` 成功，且沒有 ignored-builds 警告；T1、T2 與 lockfile 變更在同一個 commit（M1–M4、M35）。
- **AC2.** 在已 commit 的 HEAD 上，`pnpm exec open-slide sync:skills --dry-run` 回報五個 managed skills 都沒有變更；它們仍是 symlink；M7 的 LICENSE 檢查通過，`THIRD_PARTY_NOTICES.md` 不變；verifier 和 `scripts/` 的 unit test 在最終 HEAD 上通過（M5–M8）。
- **AC3.** `open-slide.config.ts` 等於 T1；dev server 對 `/__agent/status` 回 `enabled: false` 與 `providers: []`，對 M11 的兩個請求回 404；在 `getting-started` 第 1 頁打開 agent panel，內含停用訊息，沒有 Connect 按鈕、provider card 或文字輸入框（M9–M12）。
- **AC4.** `scripts.dev` 符合 T2；在 switch copy 裡以 `pnpm dev` 執行時，`/__update-check` 回 `latest: null`，且前後兩次 control run 都有效；`POST /__update-package` 回 409，copy 沒有任何變更；設了 `OSD_BASE=/x/` 時，dev server 仍在 `/` 提供服務（M13–M16、M18）。
- **AC5.** `pnpm build` 成功；`OSD_BASE` 為 `/x/` 時，`dist/index.html` 中以 `/` 開頭的 `src`、`href` 屬性都以 `/x/` 開頭，未設定時則都不是（M19–M20）。
- **AC6.** 通過 switch gate 後，在 dev server 裡：首頁列出三份 deck；walk 每份 deck，每頁都能 render；theme gallery 與 `fhsh-isiphs-universal` viewer 的每一頁都能 render；`ctf-competition-practice` 的 present mode 能走到最後一步並離開；Export as PDF 在每份 deck 都建立每頁一個 print frame。在 scaffold copy 裡，`pnpm new:deck` 產生的 deck 能 render，弄壞時顯示錯誤面板，修好並重新載入後又能 render（M21–M24、M30、M32、M36）。
- **AC7.** 在 public build 裡：篩選後 `slides/` 只剩 `ctf-competition-practice`；首頁、該 deck 與其 embed 都能 render；兩份私有 deck 的 embed 頁都不出現任何私有 deck 標題；`dist/` 含公開 deck 標題、不含任何私有 deck 標題；`/themes` 如 M31 所記錄（M25–M27、M31）。
- **AC8.** `AGENTS.md` 被取代的段落符合 T3，其他內容不變；`docs/adr/0010-open-slide-upgrade-switches.md` 等於 T4，日期取自加入它的 commit；`docs/README.md` 只多了 T5 那一行（M28、M33）。
- **AC9.** 檢查完成後，`git diff <B0> HEAD -- slides/` 與 `git status --porcelain -- slides/` 都沒有輸出；`git diff --name-only <B0> HEAD` 的每個路徑都在允許路徑內；沒有殘留的 scratch copy（M29、M34、M37）。

## 範圍外

- 修改或 patch `@open-slide/core` 原始碼（Charter rule 4）。
- 修改任何既有 deck（Charter rule 3）、allowlist、deploy workflow、theme 或全域 assets；AC9 透過允許路徑強制這一點。
- 在 deck 裡使用 embed player、PPTX 匯出或其他新功能；檢查 PPTX 或 HTML 匯出，以及 OS 列印對話框寫出的 PDF 檔。
- `@open-slide/cli`（scaffolder），本 repo 不依賴它；open-slide 桌面 app。
- `/__release-notes`、`/__restart-server`、visual editor 與 asset manager，以及 `--host` 下的 dev server 對外暴露，這些都不受兩個開關控制。
- 常駐的 verifier 檢查，確認 T1、T2 沒被拿掉（第 2 輪 4-6）：那需要修改 verifier，屬於本 epic 以外的程式碼。
- Windows：`dev` script 需要 POSIX shell。
- 主 checkout 落後的本機 `main`，以及 `chore/adopt-harness-agile` 上未 commit 的變更。

## 補充說明

- 本 epic 的第 1–3 階段，是在 epic 0002（T-0004、T-0005）與 0006（T-0009）仍有未完成 ticket 時進行的，與 AGENTS.md「Finish an epic, then return to stage 1」不符。依 R2，repo 擁有者把本 epic 的 ticket 延到 T-0009 落地之後；epic 0002 的未完成 ticket 目前沒有裁決。
- 之後若要重新開啟 agent panel，需另開 epic，並一併決定權限模式要如何鎖定。
- 若之後的 open-slide 版本提供有文件的方式關閉更新檢查，後續升級 epic 應改用它，並修訂 ADR-0010。
