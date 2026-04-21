#!/usr/bin/env bash

# th.sh - Shell Integration for th
# 
# Source this file in your ~/.bashrc or ~/.zshrc:
#   source /path/to/th.sh

# Get the absolute path to the directory where this script is located
TH_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TH_VENV="$TH_DIR/venv"
TH_PY="$TH_DIR/th.py"

# Function to run the python script securely
_run_th() {
    if [ ! -d "$TH_VENV" ]; then
        echo "Error: th virtual environment not found at $TH_VENV" >&2
        return 1
    fi
    "$TH_VENV/bin/python3" "$TH_PY" "$@"
}

# The main wrapper: usage `th ls -h` or `h ls -h`
th() {
    if [ $# -eq 0 ]; then
        echo "Usage: th <command> [args...]"
        echo "Example: th ls --help"
        return 1
    fi
    
    # Run the command and capture standard error to standard output
    "$@" 2>&1 | _run_th
}

# Short alias for quick usage
alias h="th"

# Optional: Try to detect if the user typed --help and automatically translate
auto_th() {
    local has_help=false
    for arg in "$@"; do
        if [[ "$arg" == "-h" || "$arg" == "--help" ]]; then
            has_help=true
            break
        fi
    done
    
    if $has_help; then
        "$@" 2>&1 | _run_th
    else
        "$@"
    fi
}
