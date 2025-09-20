import json
import sys
import subprocess
from typing import TypedDict


class PyrightError(TypedDict):
    message: str
    context: str


class PyrightOutput(TypedDict):
    errors: list[PyrightError]


class HookInput(TypedDict):
    session_id: str
    transcript_path: str
    cwd: str
    hook_event_name: str
    tool_name: str
    tool_input: dict
    tool_response: dict


def parse_pyright_json(json_data: dict) -> PyrightOutput:
    """
    Convert verbose pyright JSON output to minimal AI-friendly format

    Args:
        json_data: Raw pyright JSON output

    Returns:
        PyrightOutput with only essential data for AI fixing
    """
    errors: list[PyrightError] = []

    for diagnostic in json_data.get('generalDiagnostics', []):
        file_path = diagnostic['file']
        message = diagnostic['message']

        # Extract minimal source context around the error
        context = extract_source_context(
            file_path,
            diagnostic['range']['start']['line']
        )

        errors.append({
            "message": message,
            "context": context
        })

    return {"errors": errors}


def extract_source_context(file_path: str, error_line: int) -> str:
    """Extract minimal but sufficient source code context around the error line"""
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()

        # Smart context extraction - just what's needed to understand the error
        context_lines = []

        # Always include the error line
        if error_line < len(lines):
            context_lines.append(lines[error_line].rstrip())

        # For function-related errors, include function signature
        for i in range(max(0, error_line - 5), error_line):
            line = lines[i].strip()
            if line.startswith('def ') or line.startswith('class '):
                context_lines.insert(0, lines[i].rstrip())
                break

        # For import errors, that's all we need
        if 'import' in context_lines[0] if context_lines else '':
            return context_lines[0]

        return '\n'.join(context_lines)
    except (FileNotFoundError, IndexError):
        return f"Could not read file: {file_path}"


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


        # Run pyright with JSON output for parsing
        result = subprocess.run(
            ['pyright', file_path, '--outputjson'],
            capture_output=True,
            text=True
        )

        # Parse pyright output and format concisely
        pyright_output = result.stderr or result.stdout
        if pyright_output:
            pyright_data = json.loads(pyright_output)
            errors = pyright_data.get('generalDiagnostics', [])

            if errors:
                print("There are several type issues that MUST be fixed, regardless of whether or not you made them. You MUST use the MultiEdit tool", file=sys.stderr)
                for error in errors:
                    line_num = error['range']['start']['line'] + 1  # Convert to 1-based
                    message = error['message'].split('\n')[0]  # First line only
                    print(f"  Line {line_num}: {message}", file=sys.stderr)
                sys.exit(2)

        print("✅ No type errors found", file=sys.stderr)
        sys.exit(0)


    except Exception as e:
        print(f"Hook error: {e}", file=sys.stderr)
        sys.exit(0)  # Don't block Claude's workflow


if __name__ == "__main__":
    main()
