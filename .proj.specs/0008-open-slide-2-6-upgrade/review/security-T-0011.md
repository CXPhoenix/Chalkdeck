# T-0011 安全審查報告（stage 7）

## 範圍

| 項目 | 值 |
|---|---|
| Epic／票 | 0008-open-slide-2-6-upgrade／T-0011（純文件、逐字） |
| Worktree | `.worktrees/T-0011` |
| 分支 | `tickets/T-0011/open-slide-upgrade-docs` |
| Base | `49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc`（`origin/main`，PR #20 合併後，已含 T-0010 的升級） |
| Merge-base | 同 base |
| HEAD | `5ef38359ef1c5ff6dd3d3716e964ef8a98dfe720`（共 5 個 commit） |
| 分層 | 只有已 commit 的變更；pending diff 0 bytes，untracked 檔案 0 個 |
| 審查對象 | `AGENTS.md` 的「Updating open-slide」段落（agent 會照著執行的指令）、`docs/adr/0010-open-slide-upgrade-switches.md`、`docs/README.md` 一行；票檔內的驗證腳本 |

## 方法

- 依專案的 `.claude/skills/security-review/SKILL.md` 與 upstream 方法論進行，不使用 Claude 內建的同名指令。
- 三個 `harness-reviewer`，全程唯讀，Git 由 parent 擷取：一個找候選（10 個，SEC-01–SEC-10，不設信心門檻），兩個分批獨立排除誤報（SEC-01–05、SEC-06–10）。subagent 合計約 0.22M tokens。
- 所有判定都靠閱讀文字與 2.6.0 原始碼（`dist/`）推理，沒有執行重現，也沒有連網。
- 信任邊界：repo 公開；agent 照 `AGENTS.md` 執行指令；dev server 以 `pnpm dev` 在本機執行；owner 瀏覽器開的網頁不受信任；npm 套件是第三方程式碼。
- 文件不當然安全：`AGENTS.md` 會引導 agent 執行 shell 指令，所以審查「文字會不會把 agent 帶向不安全的操作，或誤述安全性質」。

## 結果

**正式 finding（本 diff 新引入、越過信任邊界、HIGH/MEDIUM 且信心 ≥ 0.8）：0 個。**

**經誤報排除確認成立、但嚴重度為 low 的缺陷：2 個（SEC-01、SEC-04）。** 兩者都在 T3 的逐字文字裡，也都源自 spec（`traceability.md`）本身，修正需要 spec 變更；交由 owner 分類。

| 候選 | 位置 | 類別 | 初判 | 誤報排除的判定 |
|---|---|---|---|---|
| SEC-01 | `AGENTS.md:235-248` | 範圍錯誤（破壞性請求沒綁定到 throwaway copy） | medium, 0.5 | **確認成立，low, 0.55**：T3 只寫 `http://localhost:<port>`，沒有寫 port 要從 copy 的 dev server 啟動輸出讀取（spec 的 Dev server 定義有，T3 沒帶過來），也沒寫 control run 結束要停掉。2.6.0 預設 port 5173、未設 strictPort，5173 被占用時 copy 會改用別的 port；agent 若照預設把 `POST /__update-package` 送到 5173，可能打到另一個沒開 update 開關的 server（例如 T-0010 之前分出的 2.2.0 worktree），在那個 checkout 執行 `pnpm add @open-slide/core@latest` 與 `sync:skills`。沒有外部攻擊者，需特定操作條件。 |
| SEC-02 | `AGENTS.md:235-238, 245-246` | 少了 cwd guard／`--force` 刪除範圍 | low, 0.4 | 不列入（low, 0.7）：T3 確實少了 spec 的 toplevel guard，但 guard 擋不住「`<tmp>` 誤填成另一個 linked worktree」；`git worktree remove` 會拒絕一般目錄與 main worktree；`cd <tmp> &&` 失敗時後續不執行。屬 hardening（exclusion 7）。較有效的改善：移除前用 `git worktree list --porcelain` 確認 `<tmp>` 是本次建立、detached 的 copy。 |
| SEC-03 | `AGENTS.md:250-252`；ADR-0010 | update 開關失效時不擋落地 | low, 0.45 | 不列入（low, 0.75）：不比 B0 更糟（2.2.0 的 update 路徑一律開啟）；重新檢查會在落地前發現失效並告知 owner；這是 owner 在 spec 核准的設計；兩個開關處理不同有其理由。若要收緊，需 spec 變更。 |
| SEC-04 | `AGENTS.md:217-219`；源自 `traceability.md` 的 Restart 定義 | 誤述安全相關性質 | low, 0.65 | **確認成立，low, 0.85**：「its in-app restart keeps the old ones」對 `package.json` 的 dev script（環境變數）成立，對 `open-slide.config.ts` 不成立。app 內 restart 走 `/__restart-server` → `exit(52)`，supervisor fork 新子程序，`loadUserConfig` 重新讀取 config，也重新解析已安裝的 core；只有 `r` 鍵（Vite `server.restart()`）沿用舊 config。照文件做完整重啟是更保守的，不會出事；但讀者會誤以為 config 變更（例如有人把 `agent.enabled` 改回 true）要完整重啟才生效。 |
| SEC-05 | `AGENTS.md:239-248` | control run 開啟 update 的暴露窗口 | low, 0.3 | 不列入（low, 0.75）：依賴既有的 SEC-02（T-0010）與幾秒的時序窗口（exclusion 8）；dev UI 只有使用者主動呼叫才會 POST；影響限於 throwaway copy。可選 hardening：control run 用非預設 `--port`、GET 完立即停止（需 spec 變更）。 |
| SEC-06 | `AGENTS.md:236` | copy 的安裝沒有 `--frozen-lockfile` | low, 0.3 | 不列入（info, 0.8）：逐字照抄 T3（`run pnpm install`），與 spec 的 Scratch copy 定義（`--frozen-lockfile`）不一致，是 spec 內部不一致；沒有攻擊者控制的輸入，pnpm 非 CI 預設 prefer-frozen，且只在 throwaway copy（exclusion 7）。 |
| SEC-07 | 受管 skills 的更新流程 | 第三方文字成為 agent 指令 | info, 0.3 | **既有**（pre_existing, info, 0.85）：B0 已有；本 diff 把 `pnpm up` 收斂成指定版本的 `pnpm add`，範圍反而縮小。建議記為之後升級 epic 的 hardening：逐行審查 `.agents/skills/` 的 diff。 |
| SEC-08 | `AGENTS.md`、ADR-0010 | 沒提到 T-0010 的 SEC-02 | info, 0.4 | **既有**（pre_existing, info, 0.85）：根因是 T-0010 的 SEC-02，owner 已分類為後續事項，且明列「T-0011 的文字與 ADR-0010」要在 close-out 的 chain analysis 一併評估；新文字沒有錯誤的安全宣稱。 |
| SEC-09 | 票檔內的 `apply.py` | 本機腳本以 cwd 為準覆寫 | info, 0.2 | 不列入（info, 0.85）：一次性落地腳本、輸入取自固定 commit、在已落地的 checkout 重跑會在寫入前失敗（exclusion 11、16、7）。 |
| SEC-10 | `AGENTS.md`、ADR-0010 對 agent panel 的描述 | 安全性質描述不精確 | info, 0.25 | **誤報**（false_positive, 0.85）：2.6.0 的 Claude provider `fullAccess` 對應 `bypassPermissions`，Codex 的 `acceptEdits`／`auto` 對應 `workspace-write`，permissionMode 預設 `auto`，所以「change any file in the repository」是準確的。 |

## 正面觀察

- 新文字把 `pnpm up` 改成指定版本的 `pnpm add @open-slide/core@<version>`，升級範圍更小。
- 明文禁止用 `pnpm exec`／`npx` 啟動 dev server 與 export `OPEN_SLIDE_MANAGED_CORE`，補上 T-0010 SEC-01 指出的書面退路。
- 開關檢查要求在 throwaway worktree 進行，並以 control run 防止「`latest: null` 是假通過」。
- 票檔內的驗證腳本只執行唯讀的 git 指令與 repo 自己的檢查，參數都是固定常數；票檔沒有 secret、本機路徑或個資。

## 排除的涵蓋範圍與限制

- 沒有實際重現 port 衝突或 X-Forwarded-Host 繞過；沒有依賴掃描；Windows 與 `--host` 對外暴露在 spec 範圍外。
- 「不要用 open-slide 桌面 app 開這個 repo」這句沒有驗證桌面 app 的實際行為；它是較保守的警告。
- 這份報告只涵蓋 T-0011 的 diff。SEC-08 與 T-0010 的 SEC-02 要在 epic 0008 close-out 的 chain analysis 一併評估。

## Owner 分類（2026-12-13）

提問：「要採用 A，讓 T-0011 照現行 spec 落地，並把 SEC-01、SEC-04 轉成之後的 spec 修訂嗎？」選項：A，照現行 spec 落地並轉後續；B，現在就修 spec、重新落地。Owner 回答：「採用 A」。

- T-0011 照現行 spec 文字落地；SEC-01、SEC-04 不阻擋。
- 後續的 spec 修訂（不在 T-0011 內進行，由 owner 決定時程），建議一併處理：
  1. SEC-01：T3 的重新檢查寫明 port 從 copy 內 dev server 的啟動輸出讀取，送 POST 前確認回應的是 copy 的 server，每次 control run 結束都要停掉。
  2. SEC-04：T3 與 `traceability.md` 的 Restart 定義改為較精確的說法：app 內 restart 沿用啟動時的環境（`package.json` 的 dev script），但會重新讀取 `open-slide.config.ts` 與已安裝的 core；`r` 鍵沿用舊 config；結論仍是完整重啟。建議先實測。
  3. 可一併考慮：SEC-02 的移除前確認（`git worktree list --porcelain`）、SEC-06 的 `--frozen-lockfile`、SEC-05 的非預設 `--port`，以及 T-0010 SEC-02 的警語。
- SEC-07、SEC-08 與 T-0010 的 SEC-02 在 epic 0008 close-out 的 chain analysis 一併評估。
