# th: AI-Powered CLI Help Translator

`th` (Translate Help) is a lightweight tool that intercepts CLI help messages and translates them using AI.

## Installation

```bash
pip install th-translate
```

## Configuration

Add one of the following configurations to your `~/.bashrc` or `~/.zshrc`:

### 1. Using DeepSeek (Recommended for Chinese)
```bash
export TH_API_KEY="your_deepseek_api_key"
export TH_BASE_URL="https://api.deepseek.com"
export TH_MODEL="deepseek-chat"
eval "$(th-translate --init)"
```

### 2. Using Gemini (Default)
```bash
export TH_API_KEY="your_gemini_api_key"
eval "$(th-translate --init)"
```

## Usage

Once configured, use `th` or the short alias `h` before any command:

```bash
h ls --help
th git commit --help
```

## How it works
It pipes the `--help` output to an LLM, which translates descriptions while preserving command syntax and terminal formatting.
