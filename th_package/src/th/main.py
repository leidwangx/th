import sys
import os
import argparse
from openai import OpenAI

SHELL_TEMPLATE = """
# th - Shell Integration
th() {{
    if [ $# -eq 0 ]; then
        echo "Usage: th <command> [args...]"
        echo "Example: th ls --help"
        return 1
    fi
    "$@" 2>&1 | {python_exec} -m th.main "$@"
}}
alias h="th"
"""

def get_init_script():
    # Get the current python executable to ensure we use the same environment
    python_exec = sys.executable
    return SHELL_TEMPLATE.format(python_exec=python_exec)

def main():
    parser = argparse.ArgumentParser(description="Translate CLI help messages.")
    parser.add_argument("--lang", default=os.environ.get("TH_LANG", "Chinese"), help="Target language for translation")
    parser.add_argument("--init", action="store_true", help="Print shell initialization script")
    
    # In 'th ls --help', the 'ls' and '--help' are extra args
    args, unknown = parser.parse_known_args()

    if args.init:
        print(get_init_script())
        return

    # Configuration from environment variables
    api_key = os.environ.get("TH_API_KEY") or os.environ.get("GEMINI_API_KEY")
    base_url = os.environ.get("TH_BASE_URL") or "https://generativelanguage.googleapis.com/v1beta/openai/"
    model_name = os.environ.get("TH_MODEL") or "gemini-2.0-flash"

    if not api_key:
        print("Error: TH_API_KEY or GEMINI_API_KEY not set.", file=sys.stderr)
        sys.exit(1)

    # Read from stdin
    if sys.stdin.isatty():
        print("Error: No input provided. Use 'th <command> --help' or pipe to this script.", file=sys.stderr)
        sys.exit(1)

    input_text = sys.stdin.read()
    if not input_text.strip():
        sys.exit(0)

    system_instruction = f"""
You are an expert technical translator. Translate the given CLI help text into {args.lang}.
CRITICAL RULES:
1. Do NOT translate command names, flags (e.g., -h, --help), or parameter names.
2. Preserve all indentation, spacing, and terminal formatting exactly as provided.
3. Only translate the descriptive text explaining what the commands or flags do.
4. Output ONLY the translated help text.
"""

    client = OpenAI(api_key=api_key, base_url=base_url)
    
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": input_text}
            ],
            stream=True,
            temperature=0.1,
        )

        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                sys.stdout.write(content)
                sys.stdout.flush()
    except Exception as e:
        print(f"\nTranslation error: {e}", file=sys.stderr)
        print("\n--- Original Output ---", file=sys.stderr)
        print(input_text)
        sys.exit(1)

if __name__ == "__main__":
    main()
