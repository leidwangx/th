# th: AI-Powered CLI Help Translator

`th` (Translate Help) is a lightweight Python and Shell tool that intercepts your CLI commands (like `ls --help` or `git -h`) and translates the parameter descriptions into your preferred language (defaulting to Chinese) using AI.

## Setup Shell Integration

Add the following to your shell configuration (`~/.bashrc` or `~/.zshrc`):

```bash
# th configuration example
export TH_API_KEY="***"
export TH_BASE_URL="https://api.deepseek.com"
export TH_MODEL="deepseek-chat"
source th/th.sh
```

Then reload your shell:
```bash
source ~/.bashrc
```

## Usage

```bash
h ls --help
th git commit -h
```

## Configuration

- `TH_LANG`: Target language (default: "Chinese")
- `TH_API_KEY`: Your API key
- `TH_BASE_URL`: API base URL
- `TH_MODEL`: Model name
