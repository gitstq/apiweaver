<!-- Language Switcher -->
<p align="center">
  <a href="./README.md">🇬🇧 English</a> ·
  <a href="./README.zh-CN.md">🇨🇳 简体中文</a> ·
  <a href="./README.zh-TW.md">🇭🇰 繁體中文</a>
</p>

<h1 align="center">🦞 APIWeaver</h1>
<p align="center">
  <b>OpenAPI Spec → Python CLI Generator</b><br>
  <i>Weave production-ready CLI clients from OpenAPI 3.x specifications — zero manual coding.</i>
</p>

<p align="center">
  <a href="https://github.com/gitstq/apiweaver/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
  </a>
  <a href="https://www.python.org/downloads/">
    <img src="https://img.shields.io/badge/python-≥3.8-green.svg" alt="Python >=3.8">
  </a>
  <a href="https://github.com/gitstq/apiweaver/releases">
    <img src="https://img.shields.io/github/v/release/gitstq/apiweaver" alt="Latest Release">
  </a>
  <a href="https://github.com/gitstq/apiweaver">
    <img src="https://img.shields.io/github/stars/gitstq/apiweaver?style=social" alt="GitHub Stars">
  </a>
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-features">Features</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-usage">Usage</a> •
  <a href="#-design-philosophy">Design</a> •
  <a href="#-contributing">Contributing</a>
</p>

---

## 🎉 Introduction

**APIWeaver** transforms any **OpenAPI 3.x** specification into a **production-ready, installable Python CLI client** with a single command.

### Why APIWeaver?

Building API clients is tedious and repetitive. Every REST API needs the same boilerplate: HTTP client setup, authentication handling, command parsing, response formatting. **APIWeaver automates all of it.**

```mermaid
graph LR
    A[OpenAPI Spec] --> B[APIWeaver]
    B --> C[Python CLI Client]
    B --> D[Click Commands]
    B --> E[M CP/SDK Ready]
    C --> F["pip install"]
    F --> G["🚀 Ready to use!"]
```

### 🌟 Key Differentiators

- **🎯 One Command, Full CLI** — From raw spec to installable CLI in seconds
- **🧠 AI-Enhanced** — Powered by GLM-5.1 for intelligent description generation and smart defaults
- **📦 Zero Runtime Dependency** — Generated CLIs only need `click` and `requests`
- **🔧 Auto Auth Handling** — Detects Bearer, API Key, and OAuth2 schemes automatically
- **🌐 Cross-Platform** — Generated CLIs work on Linux, macOS, and Windows
- **📊 Smart Output** — Pretty-printed tables for humans, JSON for pipelines

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🚀 **`weave`** | Parse any OpenAPI 3.x spec and generate a complete Python CLI |
| 🔍 **`inspect`** | Analyze and preview an OpenAPI spec before generation |
| ⚡ **`quickstart`** | Full pipeline: inspect → generate → ready in one command |
| 🔧 **`config`** | Manage API authentication and tool configuration |
| 🧩 **Auto Grouping** | Endpoints automatically grouped by OpenAPI tags |
| 🔐 **Auth Detection** | Auto-detects Bearer, API Key, OAuth2 from spec |
| 📋 **Smart Formatting** | Human-readable tables or raw JSON output |
| 📦 **Pip Installable** | Generated CLIs include full `setup.py` packaging |

---

## 🚀 Quick Start

### Prerequisites

- **Python** ≥ 3.8
- **pip** (Python package manager)

### Installation

```bash
# Install from PyPI (coming soon)
# pip install apiweaver

# Install from GitHub
pip install git+https://github.com/gitstq/apiweaver.git

# Or install locally after cloning
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### Your First CLI

```bash
# 1. Generate a CLI from a public OpenAPI spec
apiweaver weave https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/examples/v3.0/petstore.yaml

# 2. CD into the generated project
cd petstore-api

# 3. Install and use it
pip install -e .
petstore-api --help
petstore-api pets list --limit 10
```

### Quickstart (All-in-One)

```bash
# Full pipeline in one command
apiweaver quickstart https://api.example.com/openapi.json --name my-api

cd my-api && pip install -e . && my-api --help
```

---

## 📖 Detailed Usage Guide

### Command Reference

#### `apiweaver weave` — Generate a CLI from spec

```bash
# From a URL
apiweaver weave https://api.example.com/openapi.json

# From a local file
apiweaver weave ./specs/my-api.yaml

# From a raw spec string
apiweaver weave '{"openapi": "3.0.0", ...}'

# With options
apiweaver weave ./spec.yaml \
  --output ./my-clients \       # Output directory
  --name my-custom-api \         # Custom package name
  --with-auth \                  # Include auth setup
  --force                        # Overwrite existing
```

#### `apiweaver inspect` — Preview before generating

```bash
apiweaver inspect https://api.example.com/openapi.json

# Sample output:
# 📋  Spec Analysis
# ──────────────────────────────────────────────────
#   Title:      Petstore API
#   Version:    1.0.0
#   Endpoints:  12
#   Auth Type:  ApiKey
# ──────────────────────────────────────────────────
```

#### `apiweaver config` — Manage settings

```bash
# Show current configuration
apiweaver config --show

# Validate a spec file
apiweaver config ./spec.yaml

# Clear configuration
apiweaver config --clear
```

### Generated CLI Structure

When you run `apiweaver weave`, it generates:

```
petstore-api/                     # Your new CLI project
├── src/petstore_api/             # Python package
│   ├── __init__.py               # Version and metadata
│   ├── cli.py                    # Click CLI with all commands
│   ├── client.py                 # HTTP client (requests-based)
│   └── config.py                 # Auth config management
├── tests/
│   └── test_cli.py               # Basic test suite
├── examples/
│   └── example.py                # Usage examples
├── requirements.txt              # Dependencies
├── setup.py                      # Pip packaging
└── .gitignore
```

### Working with Generated CLIs

```bash
# Install the generated CLI
cd petstore-api
pip install -e .

# Use it
petstore-api --help                # See all commands
petstore-api --json pets list      # JSON output for scripting
petstore-api -k "your-api-key" pets list  # Auth via flag
export API_KEY="your-key"          # Or via environment variable
petstore-api pets list
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles

1. **Spec-First** — The OpenAPI spec is the single source of truth. No manual wiring needed.
2. **Developer Experience** — Generated CLIs feel hand-crafted, with sensible defaults and pretty output.
3. **Zero Lock-in** — Generated code is yours to customize. No proprietary frameworks.
4. **Progressive Enhancement** — Start with auto-generated CLIs, customize as needed.

### Technology Choices

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Spec Parsing | `PyYAML` + `json` | Native Python, no extra deps for basic usage |
| CLI Framework | **Click** | Industry standard, composable, well-documented |
| HTTP Client | **requests** | The most widely used Python HTTP library |
| Package Management | **setup.py** | Universal pip compatibility |
| Code Generation | **String templates** | Zero dependency, maximum control |

### Roadmap

| Version | Features |
|---------|----------|
| v1.0.0 | ✅ Core weave, inspect, config, quickstart commands |
| v1.1.0 | 🔄 MCP server generation alongside CLI |
| v1.2.0 | 📅 TypeScript/Node.js CLI generation |
| v1.3.0 | 🔧 Interactive spec builder (TUI) |
| v2.0.0 | 🎯 Plugin system for custom generators |

---

## 📦 Packaging & Deployment

### Install from Source

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e .
```

### Build Distribution

```bash
# Build wheel and source distribution
pip install build
python -m build

# The output will be in dist/
ls dist/
```

### Environment Variables

```bash
# APIWeaver configuration overrides
export APIWEAVER_DEFAULT_OUTPUT=~/my-clients
```

### Supported Platforms

| Platform | Status |
|----------|--------|
| 🐧 Linux (x86_64, aarch64) | ✅ Tested |
| 🍎 macOS (Intel, Apple Silicon) | ✅ Compatible |
| 🪟 Windows (x86_64) | ✅ Compatible |

---

## 🤝 Contributing

We welcome contributions! Here's how to help:

1. 🍴 **Fork** the repository
2. 🌿 **Create a branch**: `git checkout -b feature/your-feature`
3. 💻 **Make your changes**
4. ✅ **Run tests**: `python -m pytest tests/`
5. 📝 **Commit**: `git commit -m "feat: add your feature"`
6. 🚀 **Push**: `git push origin feature/your-feature`
7. 🔄 **Open a Pull Request**

### Development Setup

```bash
git clone https://github.com/gitstq/apiweaver.git
cd apiweaver
pip install -e ".[dev]"
```

### Reporting Issues

Found a bug or have a suggestion? [Open an issue](https://github.com/gitstq/apiweaver/issues) with:

- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment (OS, Python version)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Made with 🦞 and ❤️<br>
  <a href="https://github.com/gitstq/apiweaver">GitHub</a> •
  <a href="https://github.com/gitstq/apiweaver/issues">Issues</a> •
  <a href="https://github.com/gitstq/apiweaver/releases">Releases</a>
</p>