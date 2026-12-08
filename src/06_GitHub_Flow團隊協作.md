# 第 6 章　GitHub Flow 團隊協作

本章目標：用「開分支、發 PR、Review、Merge」的流程和隊友合作。

## 1. 團隊的鐵律

> [!warn]
> **不要直接 push 到 main。** 修改都在分支上做，再透過 Pull Request 合併。

main 是大家共用、隨時可上線的版本。**Pull Request**（PR）就是「請看看我的修改，沒問題就合併」的申請單。

## 2. 準備：邀請組員、下載倉庫

1. 組長下載 **[starter-event-page.zip](https://71next.github.io/git-course/downloads/starter-event-page.zip)** 並解壓縮，照第 2 章 `git init`、add、commit；照第 3 章建立空倉庫 `event-page` 並推上去。
2. 組長到 **Settings → Collaborators** 按 **Add people**，輸入組員的 GitHub 帳號。

    ![邀請送出後顯示 Pending Invite](assets/shots/06_collaborators.webp)

3. 組員收到 email（或 GitHub 右上角通知），按 **Accept invitation**。
4. 組員按綠色 **Code** 複製 HTTPS 網址，`cd` 到要放專案的資料夾後：

    ```bash
    git clone https://github.com/<組長帳號>/event-page.git
    cd event-page
    ```

    ![Code → HTTPS → 複製網址](assets/shots/06_clone.webp)

## 3. GitHub Flow 六步驟

![GitHub Flow 的六個步驟](assets/ch06_GitHub_Flow.svg)

### ① 開 Issue

**Issues** → **New issue**，寫下要做的事，右側 **Assignees** 指定負責人。

![Issue 會有編號，例如 #3](assets/shots/06_issue.webp)

### ② 開分支、開發、push

```bash
git switch main
git pull
git switch -c feat/speakers
# 開發、add、commit
git push -u origin feat/speakers
```

### ③ 發 Pull Request

1. 倉庫頁面點 **Compare & pull request**。（沒看到的話，push 時終端機印出的網址可以直接打開。）
2. 確認 `base: main` ← `compare: feat/speakers`。
3. 說明欄寫 `Closes #3`，合併後 Issue 會自動關閉。按 **Create pull request**。

![說明欄寫 Closes #3](assets/shots/06_open_pr.webp)

### ④ 隊友 Review

由**另一位組員**用自己的帳號打開 PR，點 **Files changed**，可以在某一行按 **+** 留言。

![在修改的那一行留言](assets/shots/06_review_comment.webp)

看完按 **Review changes**，選一種再按 **Submit review**：

| 選項 | 意思 |
|---|---|
| **Comment** | 只留意見 |
| **Approve** | 沒問題，可以合併 |
| **Request changes** | 要修改；作者改好 push 到同一分支，PR 自動更新 |

### ⑤ Merge

**Merge pull request** → **Confirm merge** → **Delete branch**。

![Approve 之後按 Confirm merge](assets/shots/06_merge.webp)

### ⑥ 本機同步

GitHub 的 main 更新了，你電腦裡的還是舊的：

```bash
git switch main
git pull
git branch -d feat/speakers
```

![pull 把 GitHub 上合併的修改拉回本機](assets/shots/06_pull.webp)

> [!tip]
> 每次開新分支前都先 `git switch main` + `git pull`，從最新的 main 開始，衝突比較少。

## 4. 練習

> [!check]
> - [ ] 我能說明為什麼不能直接 push 到 main
> - [ ] 我能說明 Merge 之後，本機為什麼還要 `git pull`
> - [ ] 我能獨立發起一個 PR
