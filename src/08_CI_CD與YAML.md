# 第 8 章　CI/CD 與 YAML

本章目標：看完能說出 CI 和 CD 的差別，並看懂一份 GitHub Actions 設定檔。

## 1. CI 和 CD

用餐廳來比喻：

- **CI（持續整合，Continuous Integration）**：廚房出餐前先試吃。菜炒焦了就退回重做，不會端到客人面前。對應到程式：每次發 PR，自動檢查程式有沒有寫錯。檢查沒過會顯示紅叉，本課約定先修好再合併，不讓錯誤進到 main。
- **CD（持續部署，Continuous Deployment）**：試吃通過後，輸送帶自動把菜送到客人桌上。對應到程式：PR 合併進 main 之後，自動把網站更新上線。

![CI 在合併前檢查，CD 在合併後部署](assets/ch08_CI_CD.svg)

做好 CI/CD 之後，你只要專心寫程式、發 PR，檢查和上線都交給機器。

## 2. GitHub Actions

**GitHub Actions** 是 GitHub 內建的自動化工具。你寫一份設定檔放進倉庫，GitHub 就會在指定的時機，開一台雲端電腦照著做。

設定檔放在固定的位置：

```text
my-portfolio/
└── .github/
    └── workflows/
        ├── ci.yml       ← 第 9 章
        └── deploy.yml   ← 第 10 章
```

> [!warn]
> 資料夾名稱 `.github` 前面有一個點，`workflows` 要加 s。拼錯了 GitHub 就找不到設定檔，什麼事都不會發生。

## 3. 設定檔的四個積木

```yaml
name: CI                  # 這個流程的名稱

on:                       # ① 什麼時候執行
  pull_request:
    branches: [main]

jobs:                     # ② 要做哪些任務
  check:                  #    任務名稱，自己取
    runs-on: ubuntu-latest   # ③ 在哪種雲端電腦上跑
    steps:                   # ④ 一步一步要做什麼
      - uses: actions/checkout@v6
      - run: echo "Hello"
```

| 積木 | 意思 | 例子 |
|---|---|---|
| `on` | 觸發時機 | `pull_request`：發 PR 時；`push`：推送時 |
| `jobs` | 任務清單 | 一份設定檔可以有多個任務 |
| `runs-on` | 雲端電腦的系統 | `ubuntu-latest` 最常用 |
| `steps` | 執行步驟 | `uses` 用別人寫好的套件；`run` 執行指令 |

## 4. YAML 的三條規則

YAML 是設定檔的格式，規則很少，但很嚴格：

1. **縮排代表層級**：本課統一一層縮排 2 個空白，同一層要對齊。`branches` 比 `pull_request` 多縮 2 格，表示它屬於 `pull_request`。
2. **不要混入 Tab 字元**：YAML 不接受 Tab 字元縮排。VS Code 按 Tab 鍵通常會插入空白，但從別處複製的內容可能夾帶 Tab。
3. **冒號後面同一行接值時要空一格**：`name: CI` 正確，`name:CI` 錯誤。像 `jobs:` 後面直接換行，內容寫在下一行並往內縮。清單項目用 `- ` 開頭，減號後面也要空一格。

> [!tip]
> 安裝了 YAML 擴充套件後，縮排錯誤會出現紅色波浪線。看到紅線先修好，再 push。

## 5. 在哪裡看執行結果

倉庫上方的 **Actions** 分頁會列出每一次執行：

- 黃色圓點：執行中。
- 綠色勾勾：成功。
- 紅色叉叉：失敗。點進去可以看到是哪一步出錯。

## 6. 練習

> [!check]
> - [ ] 我能用自己的話說出 CI 和 CD 的差別
> - [ ] 我能指出一份 YAML 的觸發時機和執行步驟
> - [ ] 我知道 YAML 要用空白縮排，不能混入 Tab 字元
