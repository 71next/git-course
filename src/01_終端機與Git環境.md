# 第 1 章　終端機與 Git 環境

本章目標：打開 VS Code 的終端機、在資料夾之間移動，並完成 Git 的身分設定。

## 1. 為什麼需要版本控制

```text
報告_final.docx
報告_final_v2.docx
報告_final_v2_真的最後版.docx
```

檔名越改越長，還是說不清哪一版才是對的。

- **Git**：裝在你電腦上的軟體，把每次修改存成一個「版本」，隨時能回去。
- **GitHub**：放 Git 專案的雲端網站，還能和別人一起改。

## 2. 課前準備

### 註冊 GitHub 帳號

到 github.com 註冊。記住註冊用的 **email**，設定 Git 時要用同一個。

### 安裝 Git：Mac

1. 按 <kbd>Command</kbd> + <kbd>空白鍵</kbd>，搜尋「終端機」並打開。
2. 輸入 `xcode-select --install`，按 Enter，跳出視窗後按「安裝」。已經裝過就跳下一步。
3. 輸入 `git --version`，看到版本號就成功。

![Mac：看到 git version 加版本號就成功（數字可能不同）](assets/shots/01_mac_git_version.webp)

其他安裝方式：[git-scm.com/download/mac](https://git-scm.com/download/mac)

### 安裝 Git：Windows

1. 到 [git-scm.com/download/win](https://git-scm.com/download/win)（會自動轉到 install/windows），點 **Click here to download**。
2. 一路按 Next 用預設選項。元件頁的 **Open Git Bash here** 預設有勾，保留。

    ![Windows 安裝程式的元件頁：Open Git Bash here 保持勾選](assets/shots/01_win_components.webp)

3. 最後一頁的 **Launch Git Bash** 預設沒勾，可以勾起來再按 Finish，或之後從開始選單打開。輸入 `git --version`。

    ![Git Bash：看到版本號就成功](assets/shots/01_win_git_version.webp)

### 安裝 VS Code 與擴充套件

到 code.visualstudio.com 下載安裝。點左側「擴充功能」圖示，搜尋並安裝：

| 擴充套件 | 用途 |
|---|---|
| **Git Graph** | 把 commit 歷史和分支畫成圖 |
| **YAML**（Red Hat 出品） | 第 8 章寫設定檔時，縮排錯會標紅線 |

![在擴充功能搜尋 Git Graph，按 Install](assets/shots/01_vscode_gitgraph.webp)

### Windows：把終端機換成 Git Bash

1. 按 <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd>，輸入 `Terminal: Select Default Profile`。
2. 選 **Git Bash**。改完要開新的終端機才會生效。

![選 Git Bash 當預設終端機](assets/shots/01_default_profile.webp)

這樣本講義的指令在 Windows 和 Mac 大多可以共用（檔案路徑寫法不同）。

## 3. 終端機的 4 個基本指令

從上方選單 **Terminal → New Terminal** 打開終端機。

| 指令 | 意思 |
|---|---|
| `pwd` | 我在哪 |
| `ls` | 這裡有什麼 |
| `cd <資料夾>` | 走過去；`cd ..` 回上一層；`cd ~` 回家目錄 |
| `clear` | 清空畫面 |

![VS Code 下方的終端機：cd ~、pwd、ls](assets/shots/01_terminal_basics.webp)

> [!tip]
> 打資料夾名稱的前幾個字再按 <kbd>Tab</kbd>，會自動補完。

## 4. 設定 Git 身分

每台電腦設定一次。引號要留著，把引號裡換成你的資料：

```bash
git config --global user.name "<你的名字>"
git config --global user.email "<GitHub 註冊用的 email>"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --list
```

- 第 3 行：新專案的主分支叫 `main`，和 GitHub 一致。
- 第 4 行：`git pull` 用「合併」方式，第 7 章會用到。

![git config --list 看到自己的名字和 email 就對了](assets/shots/01_git_config.webp)

> [!tip]
> 畫面停住、最下面出現 `:` 或 `(END)`，按 <kbd>q</kbd> 離開。

## 5. 練習

> [!practice] 練習 1-1
> 1. 用 `pwd`、`ls`、`cd` 移動到桌面，再回到原本的位置。
> 2. 完成 Git 身分設定。

> [!check]
> - [ ] 我能說出 Git 和 GitHub 的差別
> - [ ] 我會用 `pwd`、`ls`、`cd`、`clear`
> - [ ] 執行 `git config --list` 能看到自己的名字和 email
