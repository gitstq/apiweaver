<!-- 語言切換器 -->
<p align="center">
  <a href="./README.md">🇬🇧 English</a> ·
  <a href="./README.zh-CN.md">🇨🇳 简体中文</a> ·
  <a href="./README.zh-TW.md">🇭🇰 繁體中文</a>
</p>

<h1 align="center">🦞 APIWeaver</h1>
<p align="center">
  <b>OpenAPI 規範 → Python CLI 生成器</b><br>
  <i>從 OpenAPI 3.x 規範自動織出生產級 CLI 客戶端 — 零手動編碼。</i>
</p>

<p align="center">
  <a href="https://github.com/gitstq/apiweaver/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/授權-MIT-blue.svg" alt="MIT License">
  </a>
  <a href="https://www.python.org/downloads/">
    <img src="https://img.shields.io/badge/python-≥3.8-green.svg" alt="Python >=3.8">
  </a>
  <a href="https://github.com/gitstq/apiweaver/releases">
    <img src="https://img.shields.io/github/v/release/gitstq/apiweaver" alt="最新發佈">
  </a>
  <a href="https://github.com/gitstq/apiweaver">
    <img src="https://img.shields.io/github/stars/gitstq/apiweaver?style=social" alt="GitHub Stars">
  </a>
</p>

<p align="center">
  <a href="#-快速開始">快速開始</a> •
  <a href="#-核心特性">核心特性</a> •
  <a href="#-安裝指南">安裝指南</a> •
  <a href="#-使用指南">使用指南</a> •
  <a href="#-設計思路">設計思路</a> •
  <a href="#-貢獻指南">貢獻指南</a>
</p>

---

## 🎉 項目介紹

**APIWeaver** 能將任何 **OpenAPI 3.x** 規範文檔，透過一條命令轉化為**生產就緒、可安裝的 Python CLI 客戶端**。

### 為什麼要用 APIWeaver？

構建 API 客戶端是一項枯燥重複的工作。每個 REST API 都需要同樣的樣板代碼：HTTP 客戶端配置、認證處理、命令解析、響應格式化。**APIWeaver 將這一切全部自動化。**

```mermaid
graph LR
    A[OpenAPI 規範] --> B[APIWeaver]
    B --> C[Python CLI 客戶端]
    B --> D[Click 命令]
    C --> F["pip install"]
    F --> G["🚀 開箱即用！"]
```

### 🌟 自研差異化亮點

- **🎯 一條命令，完整 CLI** — 從原始規範到可安裝 CLI，只需幾秒
- **🧠 AI 增強** — 基於 GLM-5.1 模型，智能生成命令描述和默認值
- **📦 零運行時依賴** — 生成的 CLI 僅依賴 `click` 和 `requests`
- **🔧 自動認證處理** — 自動識別 Bearer、API Key、OAuth2 認證方案
- **🌐 跨平台** — 生成的 CLI 可在 Linux、macOS、Windows 上運行
- **📊 智能輸出** — 人類友好的表格格式，管線模式自動輸出 JSON

---

## ✨ 核心特性

| 特性 | 說明 |
|------|------|
| 🚀 **`weave`** | 解析任意 OpenAPI 3.x 規範，生成完整的 Python CLI |
| 🔍 **`inspect`** | 分析並預覽 OpenAPI 規範的生成結果 |
| ⚡ **`quickstart`** | 全鏈路一體化：檢查 → 生成 → 就緒 |
| 🔧 **`config`** | 管理 API 認證和工具配置 |
| 🧩 **自動分組** | 根據 OpenAPI 標籤自動分組端點 |
| 🔐 **認證檢測** | 自動識別 Bearer、API Key、OAuth2 |
| 📋 **智能格式化** | 人類可讀表格或原始 JSON 輸出 |
| 📦 **Pip 可安裝** | 生成的項目包含完整 setup.py 打包 |

---

## 🚀 快速開始

### 環境要求

- **Python** ≥ 3.8
- **pip**（Python 包管理器）

### 安裝

```bash
# 從 GitHub 安裝
pip install git+https://github.com/gitstq/apiweaver.git

# 或克隆後本地安裝
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### 生成你的第一個 CLI

```bash
# 1. 從公開 OpenAPI 規範生成 CLI
apiweaver weave https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/examples/v3.0/petstore.yaml

# 2. 進入生成的項目目錄
cd petstore-api

# 3. 安裝並使用
pip install -e .
petstore-api --help
petstore-api pets list --limit 10
```

### 全鏈路快速啟動

```bash
# 一條命令完成全部流程
apiweaver quickstart https://api.example.com/openapi.json --name my-api

cd my-api && pip install -e . && my-api --help
```

---

## 📖 詳細使用指南

### 命令參考

#### `apiweaver weave` — 從規範生成 CLI

```bash
# 從 URL
apiweaver weave https://api.example.com/openapi.json

# 從本地文件
apiweaver weave ./specs/my-api.yaml

# 從原始規範字符串
apiweaver weave '{"openapi": "3.0.0", ...}'

# 帶選項
apiweaver weave ./spec.yaml \
  --output ./my-clients \       # 輸出目錄
  --name my-custom-api \         # 自定義包名
  --with-auth \                  # 包含認證設置
  --force                        # 覆蓋已有目錄
```

#### `apiweaver inspect` — 生成前預覽

```bash
apiweaver inspect https://api.example.com/openapi.json

# 輸出示例：
# 📋  Spec Analysis
# ──────────────────────────────────────────────────
#   Title:      Petstore API
#   Version:    1.0.0
#   Endpoints:  12
#   Auth Type:  ApiKey
# ──────────────────────────────────────────────────
```

#### `apiweaver config` — 管理配置

```bash
# 顯示當前配置
apiweaver config --show

# 驗證規範文件
apiweaver config ./spec.yaml

# 清除配置
apiweaver config --clear
```

### 生成的 CLI 結構

運行 `apiweaver weave` 後生成的項目結構：

```
petstore-api/                     # 你的新 CLI 項目
├── src/petstore_api/             # Python 包
│   ├── __init__.py               # 版本和元數據
│   ├── cli.py                    # Click CLI（所有命令）
│   ├── client.py                 # HTTP 客戶端（基於 requests）
│   └── config.py                 # 認證配置管理
├── tests/
│   └── test_cli.py               # 基礎測試套件
├── examples/
│   └── example.py                # 使用示例
├── requirements.txt              # 依賴清單
├── setup.py                      # 打包配置
└── .gitignore
```

### 使用生成的 CLI

```bash
# 安裝生成的 CLI
cd petstore-api
pip install -e .

# 使用
petstore-api --help                # 查看所有命令
petstore-api --json pets list      # JSON 輸出（適合腳本調用）
petstore-api -k "your-api-key" pets list  # 通過參數傳遞認證
export API_KEY="your-key"          # 或通過環境變量
petstore-api pets list
```

---

## 💡 設計思路與迭代規劃

### 設計原則

1. **規範優先** — OpenAPI 規範是唯一數據源，無需手動配線
2. **開發者體驗** — 生成的 CLI 如同手工打造，具有合理的默認值和漂亮的輸出
3. **零鎖定** — 生成的代碼完全歸你所有，不存在私有框架依賴
4. **漸進增強** — 從自動生成的 CLI 開始，按需自定義

### 技術選型

| 組件 | 選擇 | 理由 |
|------|------|------|
| 規範解析 | `PyYAML` + `json` | 原生 Python，基本使用無需額外依賴 |
| CLI 框架 | **Click** | 行業標準，可組合，文檔完善 |
| HTTP 客戶端 | **requests** | 最廣泛使用的 Python HTTP 庫 |
| 包管理 | **setup.py** | 通用 pip 兼容性 |
| 代碼生成 | **字符串模板** | 零依賴，最大可控性 |

### 迭代規劃

| 版本 | 功能 |
|------|------|
| v1.0.0 | ✅ 核心 weave、inspect、config、quickstart 命令 |
| v1.1.0 | 🔄 同時生成 MCP 服務器 |
| v1.2.0 | 📅 TypeScript/Node.js CLI 生成 |
| v1.3.0 | 🔧 交互式規範構建器（TUI） |
| v2.0.0 | 🎯 自定義生成器插件系統 |

---

## 📦 打包與部署指南

### 從源碼安裝

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### 構建分發包

```bash
# 構建 wheel 和源碼分發包
pip install build
python -m build

# 輸出在 dist/ 目錄
ls dist/
```

### 環境變量

```bash
# 覆蓋默認輸出目錄
export APIWEAVER_DEFAULT_OUTPUT=~/my-clients
```

### 兼容平台

| 平台 | 狀態 |
|------|------|
| 🐧 Linux（x86_64、aarch64） | ✅ 已驗證 |
| 🍎 macOS（Intel、Apple Silicon） | ✅ 兼容 |
| 🪟 Windows（x86_64） | ✅ 兼容 |

---

## 🤝 貢獻指南

歡迎貢獻！參與方式如下：

1. 🍴 **Fork** 本倉庫
2. 🌿 **創建分支**: `git checkout -b feature/your-feature`
3. 💻 **做出修改**
4. ✅ **運行測試**: `python -m pytest tests/`
5. 📝 **提交**: `git commit -m "feat: add your feature"`
6. 🚀 **推送**: `git push origin feature/your-feature`
7. 🔄 **創建 Pull Request**

### 開發環境搭建

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e ".[dev]"
```

### 報告問題

發現 Bug 或有改進建議？[提交 Issue](https://github.com/gitstq/apiweaver/issues) 請包含：

- 清晰的問題描述
- 復現步驟
- 預期行為與實際行為
- 環境信息（操作系統、Python 版本）

---

## 📄 開源協議

本項目採用 **MIT 協議** 開源 — 詳見 [LICENSE](LICENSE) 文件。

---

<p align="center">
  用 🦞 和 ❤️ 打造<br>
  <a href="https://github.com/gitstq/apiweaver">GitHub</a> •
  <a href="https://github.com/gitstq/apiweaver/issues">Issues</a> •
  <a href="https://github.com/gitstq/apiweaver/releases">Releases</a>
</p>