import json
import sys
import subprocess
from typing import TypedDict

class HookInput(TypedDict):
    session_id: str
    transcript_path: str
    cwd: str
    hook_event_name: str
    tool_name: str
    tool_input: dict
    tool_response: dict

def main():
    """
    Main program - runs pyright on Python files after Claude edits them
    """
    try:
        # Read hook event data from Claude
        input_data = json.load(sys.stdin)

        # Extract file path from tool input
        tool_input = input_data.get('tool_input', {})
        file_path = tool_input.get('file_path')

        # Only run pyright on Python files
        if not file_path or not (file_path.endswith('.py') or file_path.endswith('.pyi')):
            print(f"Skipping non-Python file: {file_path}")
            sys.exit(0)


        # Run pyright with normal output
        result = subprocess.run(
            ['pyright', file_path],
            capture_output=True,
            text=True
        )

        # Output raw pyright response
        if result.returncode != 0 and result.stdout:
            print("There are several type issues that MUST be fixed, regardless of whether or not you made them. You MUST use the MultiEdit tool", file=sys.stderr)
            print(result.stdout, file=sys.stderr)
            sys.exit(2)

        print("✅ No type errors found", file=sys.stderr)
        sys.exit(0)


    except Exception as e:
        print(f"Hook error: {e}", file=sys.stderr)
        sys.exit(0)  # Don't block Claude's workflow


if __name__ == "__main__":
    main()
