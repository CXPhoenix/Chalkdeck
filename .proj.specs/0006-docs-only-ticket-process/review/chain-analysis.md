# Epic 0006 漏洞 chain 分析（close-out）

依 `docs/agents/review.md` 的「Epic close-out: chain analysis」進行。日期：2026-12-12。分析對象是已合併進 `main` 的 merge commit `e2a96b3`（PR #16，T-0009，本 epic 唯一的票）；close-out 分支只多了文件。

## 結論

**epic 0006 的缺陷組合起來，沒有任何 chain 越過安全信任邊界。** 但有兩組越過了流程或 Charter 層的邊界，交給 repo 擁有者決定：

- **K1（已發生，流程層）**：SEC-02 註明合併方式由 owner 在 stage 9 決定；owner 只說「Merge PR #16」，是 supervisor session 選了 merge commit。四個含家目錄路徑的中間 commit 因此永久留在公開歷史。
- **K11（既有，Charter rule 1）**：`deploy-pages.yml` 的 `workflow_dispatch` 可以不經 Release 部署，而 `github-pages` environment 沒有任何 deployment branch policy 或保護規則（parent 以 `gh api` 實測），所以任何分支都能用 `--ref` 部署它自己的 allowlist。這不是 epic 0006 造成的：epic 0006 第 1 輪的 4-22 已提出，並依 Ruling R1 移到 epic 0007；但 epic 0007 還沒開，`OPEN-QUESTIONS.md` 也沒有追蹤它。

`review.md` 規定越過信任邊界的 chain 要在 epic 結案前開票。兩組都已由 owner 決定：K1 追認（2026-12-12，owner：「Accept」），K11 見「K11 的處置」。其餘九組都停在 owner 合併 PR 這道人工關卡前，或只在未驗證的前提下成立。

## 輸入

- **安全 finding**，不論等級：`review/security-T-0009.md` 的 SEC-01–SEC-15（確認 0 個）。
- **stage 6 的 finding 與 owner 裁決**：票檔「Stage 6 code review」的 D1–D13、F1–F15，以及 Q8／第 9 列的核准（「核准第 1 個選項」）。
- **第 2 輪記錄但未修改的 P2**：`review/round-2.md` 中與鏈節直接相關者（4-17、4-19、4-20、4-23、4-25、4-28、4-29、4-31、4-33、4-34）。
- **信任邊界**，取自 spec、Charter 與 `security-T-0009.md`：
  - 只有 owner 能核准 test plan、checklist、票種與交給他的決定；
  - code 走 code ticket 與 TDD，不能以純文件票通過；
  - 寫進 `main` 的規則文字要經過獨立審查；
  - deck 公開要同時在 allowlist 上並發佈 Release；
  - 私密資料不進公開 repo（`docs/agents/runtime.md:135-136`：不得把 home path 複製進專案）；
  - 外部或不受信任的輸入不能讓本機 agent 執行程式碼或取得憑證。

## 方法

| 步驟 | 角色 | 內容 |
|---|---|---|
| 分析 A | `harness-reviewer`，從攻擊者出發 | 從外部可控的東西往內推：公開 PR、分支上的檔案、agent 讀到的文字、公開歷史。提出 11 條（A-1–A-11），排除 10 種組合 |
| 分析 B | `harness-reviewer`，從守門出發 | 從 epic 0006 新增或修改的守門往外推：明確核准、純文件票與 key、stage-4 閘門、code-ticket 循環、stage-6 逐字豁免、Q8、OQ-9、OQ-10。提出 15 條（B-1–B-15），排除 11 種組合 |
| 合併與查證 | parent | 依共同根源合併成 K1–K11；對兩位分析者要求的事實以 Git、`gh` 實測（下一節） |

epic 0005 另派兩位 `harness-challenger` 逐環節查證。這次沒有：兩份分析都沒有提出越過安全邊界的候選，需要查證的前提都是 Git 或 GitHub 設定上的事實，由 parent 直接實測。

## Parent 實測（2026-12-12）

| 查證項目 | 指令 | 結果 |
|---|---|---|
| stage 7 之後只改了紀錄（A-11、B-7） | `git diff --name-only b2cbc9f bea9696` | 只有票檔與 `security-T-0009.md` |
| stage 6 之後檢查清單只改了 Result（B-7） | 比較 `427315d` 與 `bea9696` 的第 1–10 列，除 Result 外逐欄比對 | 第 1–8、10 列相同；第 9 列不同，正是 owner 核准的 Q8 第二種處理 |
| commit message 與 PR 內文沒有本機路徑（A-2） | `git log --format=%B 71a9bab..e2a96b3`、`gh pr view 16 --json body`，搜尋 `/Users/`、`/private/tmp`、`claude-501` | 都沒有 |
| B 在 `main` 上（A-6） | `git merge-base --is-ancestor 71a9bab origin/main` | 是 |
| X4 與實際結果（A-8、B-4） | `traceability.md:405`；票檔最終檢查 | X4 寫「the three checks exit 0」；最終結果 unittest exit 1（兩個 B 上就失敗的測試） |
| Pages 部署限制（B-12） | `gh api repos/CXPhoenix/Chalkdeck/environments/github-pages` | `deployment_branch_policy: null`，沒有 protection rules |
| 票檔仍有本機路徑（A-2） | `grep -c /private/tmp` 票檔 | 6 處（工具輸出中的 scratchpad 路徑） |

## Chain 組

| 組 | 來源 | 內容 | 越過？ | 信心 |
|---|---|---|---|---|
| **K1** | A-1 | SEC-02 交給 owner 的合併方式，由 agent 依「Merge PR #16」選了 merge commit；四個含家目錄路徑的 commit 永久公開 | **流程層已越過**（owner 決定權）；隱私影響小：帳號名稱可由 GitHub handle 推得，`main` 早有同一路徑 | 事實高，影響低 |
| K2 | A-2、B-13 | 規則要求逐字引用 owner 的提問、完整記錄 script 輸出與 diff，卻沒有遮蔽條款（SEC-04）；第 625 行的逐字引文與「移除路徑」的核准內容互斥，也違反 `runtime.md:135-136` | 結構上可能越過；這次只露出帳號名稱、uid 與工具路徑，不是 credential | 管道中，實例高 |
| K3 | A-3 | 轉述的核准沒有出處要求；`ticket.sh` 只 grep 字串，偽造或過期的引文無法分辨（4-31 記為 inherent） | 不越過：沒有偽造證據；`按照你的建議` 被拿回重問（守門有效）；`main` 仍要 owner 合併 | 低 |
| K4 | A-4、B-1、B-2 | 「核准沿用」的措辭散在 `AGENTS.md:20-21`、`tdd`、`implement`、`codex.md`；明確核准的優先條款只在 `workflow.md`，且不涵蓋票種核准 | 不越過：已知，OQ-10 追蹤；checklist 仍須另行明確核准 | 缺口中，利用低 |
| K5 | A-5、B-8、B-9、B-10、B-11 | 票種與範圍只靠文字與未加引號的 script 檢查；`review/`、`reports/` 不限檔案類型；Deliverable 可事後修改；非 skill 的 agent 指令檔可走 verbatim | 不越過：verbatim 以外全審，stage 7 讀完整 diff，owner 合併 | 低至中 |
| K6 | A-6 | 沒有檢查 B 在 `main` 上，逐字豁免可能比對到分支自改的 spec | 不越過：T-0009 的 B 在 `main` 上（實測）；PR diff 會顯示 spec 變更 | 低 |
| K7 | A-7、B-5 | revision 3 只自審（S4），T2 又讓相符段落在 stage 6 不審措辭；最終版的規則文字沒有獨立的措辭審查 | 部分越過（流程層）；stage 7 讀過完整 diff 但只看安全面 | 事實中 |
| K8 | A-8、B-3、B-4、B-15 | Q8 第二種處理只比對失敗標頭；3.14 失敗沒人追蹤；X4 寫三項 exit 0，實際 unittest 為 1，驗收總表仍宣告 X4 成立，而 owner 的核准問題沒提到 X4 | 不越過安全邊界；X4 與宣告的矛盾是正確性問題（核准範圍被延伸到未問過的條文） | 矛盾高，影響低 |
| K9 | A-11、B-6、B-7 | 審查之後的票檔 commit 沒人審；比對輸出是自我陳述 | 不越過：實測只有 Result 與已核准的第 9 列改變；舊 traceback 行號與記錄的 script 一致 | 低 |
| K10 | A-9 | 外部 PR 的票被當真，在本機照清單執行分支上的 scripts，再用 gh 發 Release | 成立會越過，但沒有任何規則引導 agent 這樣做，且有 Claude Code 權限把關；本 epic 只多了「失敗不停止」一環 | 低 |
| **K11** | A-10、B-12 | `workflow_dispatch` 可不經 Release 部署；environment 沒有 branch policy，`--ref` 任一分支都能部署它自己的 allowlist；agent 持有 gh 權限，`workflow.md:307-308` 又有沿用授權 | **機制上越過 Charter rule 1 的 Release 那一半**；allowlist 那一半仍有效。既有問題，epic 0006 未觸碰 | 機制高，發生低 |

## 排除的組合（兩份分析合併）

- deck 不經 allowlist 與 Release 公開：本 epic 沒碰 `deploy/`；CI 有 allowlist 過濾；T1 把 allowlist 列為 code-ticket 觸發條件。
- SEC-10、SEC-11、SEC-12（未加引號、option injection、PATH）：輸入由 operator 提供，scripts 在 repo 外，CI 不執行。
- SEC-13 的 HTML：Pages 只上傳 `dist`，GitHub 不執行 HTML 裡的 JS。
- fork PR 觸發帶 secret 的 CI：沒有 `pull_request` 或 `pull_request_target` trigger。
- stage 8 瀏覽 GitHub 時被注入：讀的是自己分支的 blob view。
- 深層 JSON 讓 verifier crash：有 `RecursionError` 防護，輸入檔外部不可控。
- T-0009 本身是偽裝成純文件票的 code 變更：第 1–4 項整檔相等、第 7 項範圍檢查都通過。
- Z1 核准偽造：Z1 在 B 上就存在，經 owner 合併的 PR #15 進來。
- 分支改動比對基準：`compare.py` 以 `git show` 讀 B 上的 traceability。
- 3.13 鎖定留下第三種處理：已由 owner 改為 Q8 第二種處理。

## 殘留與追蹤

| 組 | 已有的追蹤 | 缺口 |
|---|---|---|
| K1 | owner 追認合併方式（「Accept」） | 無；四個 commit 留在歷史，不改寫 |
| K2 | SEC-04（之後的 epic，可選） | 遮蔽條款；票檔與 epic 0008 已 push 的 `review/prompt.md` 仍含本機路徑，違反 `runtime.md:135-136` |
| K4 | OQ-10 | — |
| K5、K6、K9 | SEC-06、SEC-07、SEC-10、SEC-15；round-2 4-19、4-33 | 無新的 |
| K7 | round-2 4-34（intended） | 無新的 |
| K8 | 無 | 3.14 兩個測試的追蹤；X4 與 Q8 的關係 |
| K11 | 已處置：environment 只允許 release tag 部署（見下節） | 手動推一個 `release-*` tag 而不發 Release，再對它 dispatch，仍可部署；需要 push 權限 |

## K11 的處置（2026-12-12）

owner 選擇設定 deployment policy。parent 先指出：Release 觸發的部署跑在 tag 上，只允許 `main` 會擋掉所有 Release 部署；owner 改選「只允許 release tag 的命名模式」。parent 以 `gh api` 設定並讀回：

- `deployment_branch_policy`：`{"custom_branch_policies":true,"protected_branches":false}`
- 允許清單：`tag release-*`、`tag template-v*`（現有 release 的 tag 都符合這兩個模式），沒有任何分支

效果：Release 照常部署；對 `main` 或任何分支跑 `workflow_dispatch` 都會被 environment 拒絕；只有對既有 release tag 的 dispatch 能部署。這是 GitHub 設定，不在 repo 裡，也還沒以一次真正的部署驗證過。殘留：推一個符合模式的 tag 而不發 Release 仍可部署，這需要 repo 的 push 權限。

## 不在範圍

- 這份分析只涵蓋 epic 0006 的 finding 與上述信任邊界，不代表整個專案都是安全的。
- 判定以閱讀推理為主；parent 實測的只有上表列出的 Git 與 GitHub 設定事實。
