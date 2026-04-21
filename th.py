import sys
import os
import argparse
from openai import OpenAI

def main():
    parser = argparse.ArgumentParser(description="Translate CLI help messages.")
    parser.add_argument("--lang", default=os.environ.get("TH_LANG", "Chinese"), help="Target language for translation")
    args = parser.parse_args()

    # Configuration from environment variables
    # Default to Gemini-compatible if using Google AI Studio via OpenAI shim, 
    # or easily switch to DeepSeek/Groq
    api_key = os.environ.get("TH_API_KEY") or os.environ.get("GEMINI_API_KEY")
    base_url = os.environ.get("TH_BASE_URL") or "https://generativelanguage.googleapis.com/v1beta/openai/"
    model_name = os.environ.get("TH_MODEL") or "gemini-2.0-flash"

    if not api_key:
        print("Error: TH_API_KEY or GEMINI_API_KEY not set.", file=sys.stderr)
        sys.exit(1)

    # Read all input from stdin
    if sys.stdin.isatty():
        print("Error: No input provided. Pipe a command's help output to this script.", file=sys.stderr)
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
