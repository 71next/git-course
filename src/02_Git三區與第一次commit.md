# 第 2 章　Git 三區與第一次 commit

本章目標：用 5 個指令，把修改存成一個版本。

## 1. 三個區域

![修改要經過 git add、git commit 兩步才會變成版本](assets/ch02_三區.svg)

| 區域 | 比喻 | 怎麼進去 |
|---|---|---|
| 工作區 | 草稿紙 | 你正在編輯的檔案 |
| 暫存區 | 信封 | `git add` 挑出要存的修改 |
| 版本庫 | 保險箱 | `git commit` 封好存進去，變成一個版本 |

一個版本就叫做一個 **commit**。暫存區讓你從改過的檔案裡挑出這次要存的。

## 2. 最常用的 5 個指令

| 指令 | 用途 |
|---|---|
| `git init` | 把資料夾變成 Git 倉庫（每個專案一次） |
| `git status` | 看目前狀態，不知道下一步就先打它 |
| `git add .` | 把所有修改放進暫存區 |
| `git commit -m "<訊息>"` | 存成一個版本 |
| `git log --oneline` | 看版本紀錄 |

## 3. 實作：建立作品集專案

### 步驟 1：打開專案

下載作業範本 **[starter-portfolio.zip](https://71next.github.io/git-course/downloads/starter-portfolio.zip)** 並解壓縮，在 VS Code 選 **File → Open Folder**，打開看得到 `index.html` 的那一層。

![Open Folder 選 starter-portfolio 資料夾](assets/shots/02_open_folder.webp)

打開終端機輸入 `pwd`，最後一段是 `starter-portfolio` 就對了。

### 步驟 2：git init、git status

```bash
git init
git status
```

![紅色檔案 = Git 還沒開始追蹤（Untracked）](assets/shots/02_status_untracked.webp)

> [!warn]
> `git init` 會建立隱藏的 `.git` 資料夾，所有版本都存在裡面。不要手動刪改它。

### 步驟 3：第一次 commit

```bash
git add .
git commit -m "建立作品集初始檔案"
git status
```

![看到 working tree clean，第一個版本就存好了](assets/shots/02_first_commit.webp)

### 步驟 4：改內容，再 commit 一次

1. 在 `index.html` 把姓名改成你的，**存檔**（<kbd>Cmd</kbd>/<kbd>Ctrl</kbd> + <kbd>S</kbd>）。沒存檔 Git 看不到修改。
2. `git status` 會出現 `modified: index.html`。

    ![改過但還沒 add 的檔案顯示 modified](assets/shots/02_status_modified.webp)

3. `git add .`，再 `git commit -m "修改姓名"`。

第三個版本改用 VS Code 的按鈕完成，見第 5 節。

### 步驟 5：看版本紀錄

```bash
git log --oneline
```

![三個版本都在；最前面的英數字是版本編號（commit hash）](assets/shots/02_git_log.webp)

左下角狀態列點 **Git Graph**，可以用圖形看同樣的紀錄。

## 4. 寫好 commit 訊息

| 不好 | 好 |
|---|---|
| `update` | `修改首頁標題文字` |
| `改了很多` | 拆成好幾個 commit，各自說清楚 |

> [!warn] 跳進 Vim 怎麼辦
> 忘了加 `-m` 可能會跳進 Vim 編輯器，看起來像當機。按 <kbd>Esc</kbd>，輸入 `:q!` 按 <kbd>Enter</kbd> 放棄，再加上 `-m "訊息"` 重來。

![沒加 -m 時跳出的 Vim 畫面，不是當機](assets/shots/02_vim.webp)

## 5. 用 VS Code 按鈕做同樣的事

VS Code 內建 Git。點左側分岔圖示 **Source Control**（<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>G</kbd>），圖示上的數字是改了幾個檔案。

![Changes = 工作區；M 代表修改過](assets/shots/02_scm_changes.webp)

| 面板 | 對應 | 字母 |
|---|---|---|
| **Changes** | 工作區（還沒 add） | **U** 新檔案、**M** 修改、**D** 刪除 |
| **Staged Changes** | 暫存區（已 add） | **A** 新加入 |

1. **點檔名**：左右對照，紅色刪掉、綠色新增。commit 前先看一次。
2. 檔名旁按 **+**：移到 Staged Changes，等於 `git add`。
3. 上方訊息欄**先寫說明**，再按 **Commit**，等於 `git commit -m`。

![按 + 之後檔案移到 Staged Changes；右邊是修改前後對照](assets/shots/02_scm_staged.webp)

> [!warn]
> 沒按 **+** 就按 Commit，VS Code 會問要不要全部一起 commit。不確定就按取消。

| 想做的事 | 終端機 | VS Code |
|---|---|---|
| 看哪些檔案改了 | `git status` | Source Control 面板 |
| 看改了哪幾行 | `git diff` | 點面板上的檔名 |
| 加入暫存區 | `git add <檔案>` | 檔名旁的 **+** |
| 存成版本 | `git commit -m "<訊息>"` | 寫訊息 → **Commit** |
| 上傳／下載 | `git push`／`git pull` | **Sync Changes**（第 3 章） |
| 放棄還沒 add 的修改 | `git restore <檔案>` | 彎箭頭 **Discard Changes** |

> [!note]
> 裝了中文語言套件的話，Source Control 會顯示為「原始檔控制」，位置和圖示一樣。

## 6. 練習

> [!practice] 練習 2-1
> 修改一個顏色或一段文字，完成 `git add`、`git commit`，再用 `git log --oneline` 確認多了一個版本。

> [!practice] 練習 2-2
> 再改一段文字，這次只用 Source Control 面板：點檔名看修改、按 **+**、寫訊息、按 **Commit**。最後用 `git log --oneline` 確認。

> [!check]
> - [ ] 我能說明工作區、暫存區、版本庫的差別
> - [ ] `git log --oneline` 至少有 2 筆紀錄
> - [ ] `git status` 顯示 `working tree clean`
> - [ ] 我能用 Source Control 面板完成一次 commit
