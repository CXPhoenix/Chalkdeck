# T-0009 安全審查報告（stage 7）

## 範圍

| 項目 | 值 |
|---|---|
| Epic／票 | 0006-docs-only-ticket-process／T-0009 |
| Worktree | `.claude/worktrees/stoic-bell-0e3ae9` |
| 分支 | `tickets/T-0009/docs-only-ticket-process`（審查時尚未 push） |
| Base | `71a9bab85f2fafbf67c019395a299c5225903302`（`origin/main`，即票的 B） |
| Merge-base | 同 base |
| HEAD | `b2cbc9f`（共 9 個 commit：`bd8db60`、`4cf4d81`、`54ec85f`、`b961748`、`427315d`、`ace158b`、`315d61d`、`b7a6b6e`、`b2cbc9f`） |
| 分層 | 只有已 commit 的變更；審查時沒有 pending 或 untracked 檔案 |

變更全是文件：`docs/agents/workflow.md`、`AGENTS.md`、`docs/agents/issue-tracker.md`、`GLOSSARY.md`、`.proj.specs/OPEN-QUESTIONS.md` 的 8 段逐字目標文字，以及票檔（含以文字記錄、在 repo 外執行的檢查 script）。

## 方法

- 依專案的 `.claude/skills/security-review/SKILL.md` 與 upstream 方法論進行。
- 一個 `harness-reviewer` 找候選問題，不套用信心門檻；15 個候選再整批交給另一個 `harness-reviewer` 獨立排除誤報。全程唯讀，Git 脈絡由 parent 提供。
- 信任邊界：
  - repo 是公開的；
  - `AGENTS.md`、`docs/agents/*` 與 skills 是 AI agent 會照著做的指令，agent 可用 shell、git、gh 和瀏覽器；
  - repository owner 是唯一的人類貢獻者；
  - deck 發佈由 allowlist 加 GitHub Release 把關，這次沒有動到；
  - 票檔裡的 script 只以文字記錄，由實作 agent 在 repo 外執行。
- 判定都靠閱讀程式碼與文件推理。parent 實際執行的只有 Git 查證：`git log -S/Users/phoenix 71a9bab..HEAD` 列出 `bd8db60`、`4cf4d81`、`ace158b`、`315d61d`；`origin/main` 的 `.proj.specs/0006-docs-only-ticket-process/review/prompt.md` 已含同一個家目錄路徑。

## 結果

**確認的安全 finding：0 個。** 15 個候選都沒有跨越信任邊界，也沒有達到 HIGH／MEDIUM 且信心 ≥ 0.8 的報告門檻。其中 6 項是真實存在的流程或正確性問題，列在下表供 owner 決定。

| 候選 | 位置 | 類別 | 初判 | 判定 | 理由（摘要） | 修正歸屬 |
|---|---|---|---|---|---|---|
| SEC-01 | 票檔第 625 行 | 家目錄路徑 | low, 0.95 | 非安全缺陷，info | 只透露本機帳號名稱，公開的 GitHub handle 就推得出來，`main` 上也早已出現；這一處在 owner 核准提問的逐字引文裡。 | 可選；不是安全上的必要修正 |
| SEC-02 | 中間 commit 歷史 | 家目錄路徑 | low, 0.7 | 非安全缺陷，info | 洩漏內容和 SEC-01 相同。改寫歷史會讓票檔記錄的 SHA 失效、破壞證據鏈。 | 由 owner 在 stage 9 決定合併方式 |
| SEC-03 | 票檔多處 | 本機環境路徑 | info, 0.9 | 誤判，info | scratchpad 與工具鏈路徑不是 credential。 | 不需修正 |
| SEC-04 | `workflow.md` 記錄規則 | 缺少遮蔽條款 | low, 0.6 | 非安全缺陷，low（hardening） | 找不到具體的機密外洩路徑；建議日後補「紀錄前先遮蔽 secret／token」。 | 之後的 epic（要改 spec 文字） |
| SEC-05 | `workflow.md` 核准規則 | 核准偽造 | low, 0.4 | 誤判，info | 新規則比 B 版更嚴；偽造核准的後果只停在流程層，發佈仍須 owner 的 GitHub 權限。 | 之後的 epic，可選 |
| SEC-06 | `workflow.md`、`GLOSSARY.md` 票種定義 | 信任邊界分類 | low, 0.45 | 誤判，info | 票種由 owner 在 stage 4 核准；verbatim 豁免只涵蓋與核准 spec 逐字相同的區段，stage 7 照跑。 | 不需修正 |
| SEC-07 | `workflow.md` T2 段落、票檔 | 比對輸出為自我陳述 | low, 0.45 | 非安全缺陷，low（流程） | 攻擊者得是實作 agent 自己，那是流程本身管理的對象。紀錄中 rev1 的路徑改寫是 owner 核准的，但削弱了逐字性。 | 之後的 epic（script 附 hash 或由 reviewer 重跑） |
| SEC-08 | `workflow.md` Q8、`checks.sh` rev2 | 既有失敗遮蔽新失敗原因 | low, 0.5 | 非安全缺陷，low（正確性） | rev2 只比對 FAIL／ERROR 標頭與摘要；本票的 scope 檢查確保 script 沒被改動。Python 3.14 相容問題需另行追蹤。 | 3.14 問題另開票或 OQ；比對嚴格度屬之後的 epic |
| SEC-09 | `workflow.md` C3 | stage 6 之後的票檔變更 | info, 0.35 | 非安全缺陷，info（流程） | `315d61d` 在 stage 6 範圍之後改了第 9 列，但有 owner 明確核准，本次 stage 7 也涵蓋完整 diff。 | 規則若要改，屬之後的 epic |
| SEC-10 | 票檔 `scope.sh` | shell 未加引號 | low, 0.55 | 非安全缺陷，low（穩健性） | 能在這個分支建檔的只有 owner 或實作 agent。 | 改 script 等於改已核准的列，不在本票處理 |
| SEC-11 | 票檔各 script | git option injection | info, 0.2 | 誤判，info | `<B>` 是 operator 自己給的 argv，屬可信任輸入。 | 不需修正 |
| SEC-12 | `checks.sh` rev1／rev2 | 執行來源 | info, 0.1 | 誤判，info | `PY` 與 PATH 是可信任的環境值，執行的是 repo 自己的程式碼。 | 不需修正 |
| SEC-13 | `workflow.md` review／reports 豁免 | 範圍豁免 | info, 0.3 | 誤判，info | 部署只上傳 `dist`，GitHub 不執行 HTML 裡的 JS，也不是新引入的規則。 | 不需修正 |
| SEC-14 | skills、`docs/agents/codex.md` | 核准沿用的措辭 | info, 0.3 | 既有問題，已追蹤 | B 之前就存在；本票宣告了優先順序，並登記為 OQ-10。 | OQ-10 的 template-work epic |
| SEC-15 | `issue-tracker.md` key 值 | 沒有機器檢查 | info, 0.2 | 非安全缺陷，info（正確性） | 誤寫的後果只停在流程分類，不跨越信任邊界。 | 之後的 epic（例如在 verify-project 加檢查） |

## 已檢查且乾淨的項目

- diff 裡沒有 token、API key、私鑰、密碼或 email。
- 變更檔與 `traceability.md` 沒有 zero-width 或 bidi 等隱藏 Unicode 字元，也沒有 HTML comment、`<script>` 或 `javascript:` 連結。
- `compare.py` 用 list 形式呼叫 subprocess（不經 shell），只讀已 commit 的 tree。
- 沒有碰到 `deploy/public-decks.txt`、Charter Must-hold、stage 9 或 Release 流程，發佈閘門不變。
- `AGENTS.md` hard rule 2 與 pipeline 第 5 列反而加嚴了：要 owner 明確核准，coverage 表也須在 stage 6 之前完成。

## 不在本次範圍

- dependency scanning、可用性與 rate limiting：本次沒有新增依賴，也沒有服務端程式碼。
- 跨票的 chain analysis：留到 epic close-out。
- GitHub 實際渲染：E1，在 stage 8 驗證。
- 這份報告只說明以上範圍內審查過的內容，不代表整個專案都是安全的。
