# Epic 0006 retrospective（純文件票的流程與更嚴格的 code-ticket 循環）

日期：2026-12-12。範圍從 stage 1（`grill.md`，2026-11-09）開始，到 T-0009 合併進 `main`（merge commit `e2a96b3`）為止。依 Agile 原則 12，這份紀錄只回答一個問題：下一個 epic 要改哪些做法。

## 結果

- **spec 與唯一的票都已合併進 `main`。**
  - spec、審查紀錄與 T-0009：PR #15，merge `71a9bab`。
  - T-0009（八段目標文字寫進 `workflow.md`、`AGENTS.md`、`issue-tracker.md`、`GLOSSARY.md`、`OPEN-QUESTIONS.md`）：PR #16，merge `e2a96b3`。
- **stage 3**：第 1 輪 P0 2、P1 56、P2 68，依 Ruling R1 把緊急下架例外拆到 epic 0007；第 2 輪 P0 0、P1 46、P2 109。revision 3 自審後不再送審（Ruling S4）。
- **stage 5**：T-0009 是第一張純文件票，用一份 10 項的驗收檢查清單取代 TDD。清單經 owner 明確核准（「核准」）；第 1–9 項在最後一個 commit `3968e8a` 全部符合 Expected。
- **stage 6**：Standards（D1–D13）與 Spec（F1–F15）兩軸。`compare.py` 整檔相等比對成立，所以八段逐字區段不再審措辭；票檔紀錄的錯誤已修正。
- **stage 7**：15 個候選，確認的 finding 0 個（`review/security-T-0009.md`）。
- **stage 8**：在 GitHub 檔案頁面（built-in browser pane）確認五個檔案正確渲染，每段文字以 SHA-256 核對。
- **chain analysis**：見 `review/chain-analysis.md`。26 條候選合併成 K1–K11，沒有越過安全邊界的 chain；K1（合併方式由 agent 決定）與 K11（`workflow_dispatch` 可不經 Release 部署，既有問題）交給 owner，列在下面「交給 owner 的決定」。

## 做得好、下次照做

1. **整檔相等比對讓逐字豁免有根據。** `compare.py` 從 B 上的 traceability 取出目標文字、套到 B 的檔案，再和 HEAD 整檔比對。這比「區段相符」更嚴，也證明區段以外沒有變更，stage 6 因此可以合理跳過措辭審查。
2. **既有失敗逐字寫進 Expected。** Q8 第二種處理把 B 上就失敗的兩行原文放進 Expected，多出任何一行失敗都會判失敗，而不是整個忽略 unittest 的結果。
3. **模糊的核准被拿回重問。** owner 回「按照你的建議」時，選項裡沒有標示建議，agent 沒有自行解讀，而是附上完整內容重問，拿到「核准第 1 個選項」。新的明確核准規則在第一張票就發揮作用。
4. **stage 8 驗證真正的渲染面。** GitHub 檔案頁面的表格表頭、YAML code block、新連結都逐一確認，每段頁面文字都以雜湊核對，抓到了表格 `||` 讓 Result 欄消失的錯誤（F1）。

## 下次要改

1. **執行環境在核准前就要確定。** checklist 先把 Python 釘在 3.13 才送核准，stage 6 才發現這不是 Q8 允許的兩種處理之一（D2、F2）。
   - **改法**：送核准前，在 B 上用 `sh` 實際會找到的 interpreter 跑一次既有檢查；任何既有失敗先依 Q8 請 owner 選處理方式，再送整份清單核准。
2. **本機路徑被寫進公開紀錄。** 票檔的 B 紀錄、`checks.sh` 第 1 版、traceback 與逐字引文都含家目錄或 scratchpad 路徑（SEC-01–SEC-03），違反 `docs/agents/runtime.md:135-136`；epic 0008 已 push 的 `review/prompt.md` 也一樣。四個中間 commit 已隨 merge commit 永久公開（chain K1、K2）。
   - **改法**：commit 前掃描 `/Users/`、`/private/tmp`、`/opt/homebrew` 等本機路徑；記錄時寫成 `~`、`<scratchpad>`、`<repo>`。給 owner 的提問一開始就不要放本機路徑，免得逐字引用時無法移除。
3. **核准範圍被延伸到沒問過的條文。** Q8 的核准問題只問要不要改第 9 列，但驗收總表接著宣告 X4（三項檢查 exit 0）成立，而實際 unittest 是 1（chain K8）。
   - **改法**：改動已核准列時，提問要列出這個改動會影響哪些 AC 或 X 條文的字面，並請 owner 一併核准。
4. **wrapper 迴圈的 zsh 引號錯誤，讓四個指令沒照寫的跑。** 第一次在 `b961748` 執行時，第 3、5–7 項的參數被併成一個字。
   - **改法**：每個清單項目各自一次呼叫，或一律用 `sh` 執行 wrapper；結果紀錄要包含實際送出的 argv。
5. **提問選項沒有標示建議。** 第 9 列的提問列了三個選項但沒標建議，owner 回「按照你的建議」只好重問。
   - **改法**：凡是請 owner 在選項中做決定，都標出建議的那一個。
6. **交給 owner 的決定被 agent 代決。** SEC-02 註明合併方式由 owner 在 stage 9 決定，supervisor session 卻在 owner 只說「Merge PR #16」時自行選了 merge commit（chain K1）。
   - **改法**：執行 stage 9 前，先比對票與審查紀錄中所有「交給 owner」的項目；還沒得到明確回答的，就先問，不依沿用授權代決。
7. **新的 epic 在前一個還沒完成時就開始。** epic 0008 的 stage 1–3 在 0006（T-0009）與 0002（T-0004、T-0005）仍有未完成票時進行，與 `AGENTS.md`「Finish an epic」不符；Ruling R2 只延後了 0008 的票。
   - **改法**：開新 epic 的 stage 1 前，先列出所有非 `done` 的票，請 owner 決定先後。

## 交給 owner 的決定

1. **K1：追認 PR #16 的合併方式嗎？** merge commit 已經做了，無法無痕撤回；改寫 `main` 的歷史會讓票檔記錄的 SHA 失效。要追認，還是要另外處理那四個 commit？
2. **K11：已決定。** owner 選擇設定 deployment policy；`github-pages` environment 現在只允許 `release-*`、`template-v*` 兩種 tag 部署（`review/chain-analysis.md`「K11 的處置」）。殘留的「推 tag 不發 Release」需要 push 權限；`workflow_dispatch` trigger 本身與緊急下架例外仍歸 epic 0007。
3. **Python 3.14 下失敗的兩個深層巢狀測試**（`test_i1_deep_nesting`、`test_deeply_nested_baseline_is_a_baseline_line`）：開一張 template-work 票把它們改成與版本無關，還是記成 OQ？
4. **本機路徑清理**：要不要開一張純文件票，把 T-0009 票檔與 epic 0008 `review/prompt.md` 裡的本機路徑改成占位符（只改目前的 tree，不改寫歷史）？
5. **SEC-04、SEC-05、SEC-07、SEC-09、SEC-10、SEC-15 的規則強化**（遮蔽條款、轉述核准的出處、審查後 commit、key 的機器檢查等）：要不要併成一個之後的 epic？
6. **epic 0002 未完成的 T-0004、T-0005**：繼續、延後，還是結案取消？

第 2 項已回答；其餘五項你現在就能回答，所以沒有寫進 `OPEN-QUESTIONS.md`。retrospective 也沒有新增 ADR：上面的改法都還沒經過你決定。

## 下一步

- 依你對上面第 6 項的回答，決定 epic 0007、0002 與 0008 的先後。epic 0008 已通過 stage 3，現在可以 rebase 到新的 `main`。
- 仍然開著的 OQ：OQ-1 到 OQ-10。其中 OQ-9（要不要有一支記錄 script 強制「一列一個循環」）與 OQ-10（skills 尚未寫入 epic 0006 的規則）是本 epic 新增的。
- **可清理的 worktree**：`.worktrees/epic-0006`、T-0009 的 `.claude/worktrees/stoic-bell-0e3ae9` 都已合併，經你同意後可以移除；close-out 分支合併之後，`.worktrees/epic-0006-closeout` 也一樣。

## 成本紀錄

各階段的 subagent tokens，數字取自紀錄或完成通知，不含主 session：

| 階段 | Agent 數 | Subagent tokens |
|---|---|---|
| adversarial review（stage 3，兩輪） | 8 | 約 1.17M（第 1 輪 0.55M、第 2 輪 0.62M） |
| T-0009 code review（stage 6） | 2 | 未記錄 |
| T-0009 安全審查（stage 7） | 2 | 未記錄 |
| chain analysis（close-out） | 2 | 約 0.29M（A 0.13M、B 0.16M） |

有紀錄的合計約 1.46M subagent tokens；stage 1、2、4、5 與 T-0009 的 stage 6、7 沒有記錄用量。chain analysis 這次沒有派 challenger 逐環節查證：兩份分析都沒有提出越過安全邊界的候選，需要查證的前提都是 Git 或 GitHub 設定上的事實，由 parent 直接實測。代價是 K1–K11 的分級沒有經過獨立 challenge。
