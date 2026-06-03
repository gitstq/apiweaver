<!-- 语言切换器 -->
<p align="center">
  <a href="./README.md">🇬🇧 English</a> ·
  <a href="./README.zh-CN.md">🇨🇳 简体中文</a> ·
  <a href="./README.zh-TW.md">🇭🇰 繁體中文</a>
</p>

<h1 align="center">🦞 APIWeaver</h1>
<p align="center">
  <b>OpenAPI 规范 → Python CLI 生成器</b><br>
  <i>从 OpenAPI 3.x 规范自动织出生产级 CLI 客户端 — 零手工编码。</i>
</p>

<p align="center">
  <a href="https://github.com/gitstq/apiweaver/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/许可证-MIT-blue.svg" alt="MIT License">
  </a>
  <a href="https://www.python.org/downloads/">
    <img src="https://img.shields.io/badge/python-≥3.8-green.svg" alt="Python >=3.8">
  </a>
  <a href="https://github.com/gitstq/apiweaver/releases">
    <img src="https://img.shields.io/github/v/release/gitstq/apiweaver" alt="最新发布">
  </a>
  <a href="https://github.com/gitstq/apiweaver">
    <img src="https://img.shields.io/github/stars/gitstq/apiweaver?style=social" alt="GitHub Stars">
  </a>
</p>

<p align="center">
  <a href="#-快速开始">快速开始</a> •
  <a href="#-核心特性">核心特性</a> •
  <a href="#-安装指南">安装指南</a> •
  <a href="#-使用指南">使用指南</a> •
  <a href="#-设计思路">设计思路</a> •
  <a href="#-贡献指南">贡献指南</a>
</p>

---

## 🎉 项目介绍

**APIWeaver** 能将任何 **OpenAPI 3.x** 规范文档，通过一条命令转化为**生产就绪、可安装的 Python CLI 客户端**。

### 为什么要用 APIWeaver？

构建 API 客户端是一项枯燥重复的工作。每个 REST API 都需要同样的样板代码：HTTP 客户端配置、认证处理、命令解析、响应格式化。**APIWeaver 将这一切全部自动化。**

```mermaid
graph LR
    A[OpenAPI 规范] --> B[APIWeaver]
    B --> C[Python CLI 客户端]
    B --> D[Click 命令]
    C --> F["pip install"]
    F --> G["🚀 开箱即用！"]
```

### 🌟 自研差异化亮点

- **🎯 一条命令，完整 CLI** — 从原始规范到可安装 CLI，只需几秒
- **🧠 AI 增强** — 基于 GLM-5.1 模型，智能生成命令描述和默认值
- **📦 零运行时依赖** — 生成的 CLI 仅依赖 `click` 和 `requests`
- **🔧 自动认证处理** — 自动识别 Bearer、API Key、OAuth2 认证方案
- **🌐 跨平台** — 生成的 CLI 可在 Linux、macOS、Windows 上运行
- **📊 智能输出** — 人类友好的表格格式，管线模式自动输出 JSON

---

## ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 🚀 **`weave`** | 解析任意 OpenAPI 3.x 规范，生成完整的 Python CLI |
| 🔍 **`inspect`** | 分析并预览 OpenAPI 规范的生成结果 |
| ⚡ **`quickstart`** | 全链路一体化：检查 → 生成 → 就绪 |
| 🔧 **`config`** | 管理 API 认证和工具配置 |
| 🧩 **自动分组** | 根据 OpenAPI 标签自动分组端点 |
| 🔐 **认证检测** | 自动识别 Bearer、API Key、OAuth2 |
| 📋 **智能格式化** | 人类可读表格或原始 JSON 输出 |
| 📦 **Pip 可安装** | 生成的项目包含完整 setup.py 打包 |

---

## 🚀 快速开始

### 环境要求

- **Python** ≥ 3.8
- **pip**（Python 包管理器）

### 安装

```bash
# 从 GitHub 安装
pip install git+https://github.com/gitstq/apiweaver.git

# 或克隆后本地安装
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### 生成你的第一个 CLI

```bash
# 1. 从公开 OpenAPI 规范生成 CLI
apiweaver weave https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/examples/v3.0/petstore.yaml

# 2. 进入生成的项目目录
cd petstore-api

# 3. 安装并使用
pip install -e .
petstore-api --help
petstore-api pets list --limit 10
```

### 全链路快速启动

```bash
# 一条命令完成全部流程
apiweaver quickstart https://api.example.com/openapi.json --name my-api

cd my-api && pip install -e . && my-api --help
```

---

## 📖 详细使用指南

### 命令参考

#### `apiweaver weave` — 从规范生成 CLI

```bash
# 从 URL
apiweaver weave https://api.example.com/openapi.json

# 从本地文件
apiweaver weave ./specs/my-api.yaml

# 从原始规范字符串
apiweaver weave '{"openapi": "3.0.0", ...}'

# 带选项
apiweaver weave ./spec.yaml \
  --output ./my-clients \       # 输出目录
  --name my-custom-api \         # 自定义包名
  --with-auth \                  # 包含认证设置
  --force                        # 覆盖已有目录
```

#### `apiweaver inspect` — 生成前预览

```bash
apiweaver inspect https://api.example.com/openapi.json

# 输出示例：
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
# 显示当前配置
apiweaver config --show

# 验证规范文件
apiweaver config ./spec.yaml

# 清除配置
apiweaver config --clear
```

### 生成的 CLI 结构

运行 `apiweaver weave` 后生成的项目结构：

```
petstore-api/                     # 你的新 CLI 项目
├── src/petstore_api/             # Python 包
│   ├── __init__.py               # 版本和元数据
│   ├── cli.py                    # Click CLI（所有命令）
│   ├── client.py                 # HTTP 客户端（基于 requests）
│   └── config.py                 # 认证配置管理
├── tests/
│   └── test_cli.py               # 基础测试套件
├── examples/
│   └── example.py                # 使用示例
├── requirements.txt              # 依赖清单
├── setup.py                      # 打包配置
└── .gitignore
```

### 使用生成的 CLI

```bash
# 安装生成的 CLI
cd petstore-api
pip install -e .

# 使用
petstore-api --help                # 查看所有命令
petstore-api --json pets list      # JSON 输出（适合脚本调用）
petstore-api -k "your-api-key" pets list  # 通过参数传递认证
export API_KEY="your-key"          # 或通过环境变量
petstore-api pets list
```

---

## 💡 设计思路与迭代规划

### 设计原则

1. **规范优先** — OpenAPI 规范是唯一数据源，无需手动配线
2. **开发者体验** — 生成的 CLI 如同手工打造，具有合理的默认值和漂亮的输出
3. **零锁定** — 生成的代码完全归你所有，不存在私有框架依赖
4. **渐进增强** — 从自动生成的 CLI 开始，按需自定义

### 技术选型

| 组件 | 选择 | 理由 |
|------|------|------|
| 规范解析 | `PyYAML` + `json` | 原生 Python，基础使用无需额外依赖 |
| CLI 框架 | **Click** | 行业标准，可组合，文档完善 |
| HTTP 客户端 | **requests** | 最广泛使用的 Python HTTP 库 |
| 包管理 | **setup.py** | 通用 pip 兼容性 |
| 代码生成 | **字符串模板** | 零依赖，最大可控性 |

### 迭代规划

| 版本 | 功能 |
|------|------|
| v1.0.0 | ✅ 核心 weave、inspect、config、quickstart 命令 |
| v1.1.0 | 🔄 同时生成 MCP 服务器 |
| v1.2.0 | 📅 TypeScript/Node.js CLI 生成 |
| v1.3.0 | 🔧 交互式规范构建器（TUI） |
| v2.0.0 | 🎯 自定义生成器插件系统 |

---

## 📦 打包与部署指南

### 从源码安装

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### 构建分发包

```bash
# 构建 wheel 和源码分发包
pip install build
python -m build

# 输出在 dist/ 目录
ls dist/
```

### 环境变量

```bash
# 覆盖默认输出目录
export APIWEAVER_DEFAULT_OUTPUT=~/my-clients
```

### 兼容平台

| 平台 | 状态 |
|------|------|
| 🐧 Linux（x86_64、aarch64） | ✅ 已验证 |
| 🍎 macOS（Intel、Apple Silicon） | ✅ 兼容 |
| 🪟 Windows（x86_64） | ✅ 兼容 |

---

## 🤝 贡献指南

欢迎贡献！参与方式如下：

1. 🍴 **Fork** 本仓库
2. 🌿 **创建分支**: `git checkout -b feature/your-feature`
3. 💻 **做出修改**
4. ✅ **运行测试**: `python -m pytest tests/`
5. 📝 **提交**: `git commit -m "feat: add your feature"`
6. 🚀 **推送**: `git push origin feature/your-feature`
7. 🔄 **创建 Pull Request**

### 开发环境搭建

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e ".[dev]"
```

### 报告问题

发现 Bug 或有改进建议？[提交 Issue](https://github.com/gitstq/apiweaver/issues) 请包含：

- 清晰的问题描述
- 复现步骤
- 预期行为与实际行为
- 环境信息（操作系统、Python 版本）

---

## 📄 开源协议

本项目采用 **MIT 协议** 开源 — 详见 [LICENSE](LICENSE) 文件。

---

<p align="center">
  用 🦞 和 ❤️ 打造<br>
  <a href="https://github.com/gitstq/apiweaver">GitHub</a> •
  <a href="https://github.com/gitstq/apiweaver/issues">Issues</a> •
  <a href="https://github.com/gitstq/apiweaver/releases">Releases</a>
</p>