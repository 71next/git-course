# 第 3 章　推上 GitHub

本章目標：把本機倉庫上傳到 GitHub，養成「改、add、commit、push」的習慣。

## 1. 本機倉庫與遠端倉庫

![本機用 git push 上傳，用 git pull 下載](assets/ch03_本機與遠端.svg)

- **遠端倉庫**：GitHub 上的專案，習慣取名 `origin`。
- `git push` 上傳新版本；`git pull` 把 GitHub 上的新版本拿回來。

## 2. 在 GitHub 建立倉庫

右上角 **+** → **New repository**：名稱填 `my-portfolio`、選 **Public**，README、.gitignore、license **都不要加**，按 **Create repository**。

![建立空倉庫：下面三個選項都保持不加](assets/shots/03_new_repo.webp)

> [!warn]
> 勾了 README，GitHub 會多一個你本機沒有的版本，第一次 push 會被拒絕。

## 3. 連結並推送

確認上方選 **HTTPS**，複製 **…or push an existing repository from the command line** 這三行，貼到 VS Code 終端機：

![複製黃框這三行](assets/shots/03_quick_setup.webp)

```bash
git remote add origin https://github.com/<你的帳號>/my-portfolio.git
git branch -M main
git push -u origin main
```

| 指令 | 意思 |
|---|---|
| `git remote add origin <網址>` | 遠端倉庫在這裡，叫 origin |
| `git branch -M main` | 分支命名為 main |
| `git push -u origin main` | 上傳；`-u` 讓之後只打 `git push` |

### 第一次 push 要登入

會跳出登入視窗（Mac 通常是 VS Code 的、Windows 通常是 Git Credential Manager 的），用瀏覽器登入並授權，帳號選剛才建倉庫的那個。

![在瀏覽器授權 VS Code 存取 GitHub](assets/shots/03_authorize.webp)

登入資訊會存在這台電腦，過期或被撤銷才要重新登入。

> [!note]
> 終端機直接要你輸入密碼的話，**不要**打 GitHub 登入密碼，看附錄 B「push 時要求輸入密碼」。

### 確認成功

重新整理 GitHub，點 commits，紀錄和 `git log` 一樣。

![GitHub 上的 commits 和 git log 看到的一樣](assets/shots/03_commits.webp)

## 4. 日常循環

```bash
git add .
git commit -m "<改了什麼>"
git push
```

**完成一個小段落就 commit，結束工作前 push。**

push 沒有錯誤，再到 GitHub 看最新的 commit，就確定上傳成功。（`git status` 的 `up to date` 不會即時去 GitHub 查。）

### 用 VS Code 推送

第一次 push 用終端機做完後，在 Source Control 面板 commit 完，按鈕會變成 **Sync Changes**，數字是還沒上傳的版本數。按下去會先 pull 再 push。

![Sync Changes 旁的 1↑ 表示有 1 個版本還沒上傳](assets/shots/03_sync_changes.webp)

> [!tip]
> Sync Changes 跳出錯誤時，回終端機打 `git push`，錯誤訊息比較清楚。

## 5. AI 輔助（選修）：用 Claude Code 寫 commit

Claude Code 是在終端機裡工作的 AI 助手，會讀檔、幫你下 git 指令。**沒有帳號可以直接跳到第 6 節。**

> [!note]
> 需要 Claude 的 **Pro 以上付費帳號**（或 Max、Team、Enterprise、Console），免費方案不能用。系統需求：macOS 13.0 以上、Windows 10 1809 以上。Windows 上 Git for Windows 是選用的（沒裝會改用 PowerShell），第 1 章已裝好，它就會用 Git Bash。

### 安裝與登入

Mac 貼到**終端機**：

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows 貼到 **PowerShell**：

```powershell
irm https://claude.ai/install.ps1 | iex
```

1. 關掉 VS Code 重開，執行 `claude --version` 看到版本號就成功。

    ![claude --version 看到版本號（數字可能不同）](assets/shots/03_claude_version.webp)

2. 在作品集資料夾輸入 `claude`，照瀏覽器指示登入。
3. 問你是否信任資料夾時，預設停在 `No, exit`：先按 <kbd>↓</kbd> 選 `Yes, I trust this folder` 再按 Enter。

### 請它 commit

改好存檔後輸入：

```text
看 git status，幫我寫 commit 訊息並 commit
```

它會先直接查看狀態和差異，要執行 `git add`、`git commit` 前才停下來問你：

![框裡就是它要執行的指令，看懂了再選 1. Yes](assets/shots/03_claude_permission.webp)

- 看不懂或不想要，選 `No` 或按 <kbd>Esc</kbd>。
- 其他 `Yes` 開頭的選項會讓它之後不再問，初學先不要選。
- commit 訊息最後會多一行 `Co-Authored-By: Claude ...`。
- 輸入 `/exit` 離開。**push 還是自己來。**

> [!warn]
> 不要把密碼、token、`.env` 這類機密貼給 AI，也不要讓它讀這類檔案。

## 6. 練習

> [!practice] 練習 3-1
> 改背景顏色，完成 add、commit、push，再到 GitHub 確認看得到新的 commit。

> [!check]
> - [ ] 我能說明 push 和 pull 的差別
> - [ ] GitHub 頁面上看得到我的檔案和 commit 紀錄
> - [ ] 我能獨立完成一次 add、commit、push
