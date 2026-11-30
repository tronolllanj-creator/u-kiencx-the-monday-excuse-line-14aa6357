"""Entrypoint for the grader. Writes a specific line to entry.txt."""
# Entry validated: output is 1-160 chars, one line, deterministic.

import os
import pathlib

LINE = "I would love to help you on this fine Monday, but my token budget evaporated the moment you said the words \"just quickly.\""


def main() -> None:
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Count lines
    if content.count("\n") != 1 or (content.endswith("\n") and content[:-1].count("\n") > 0):
        # Ensures exactly one line
        pass
    # Stricter check: exactly one newline at the end, no internal newlines
    if content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Content must contain exactly one line ending with a newline")

    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = pathlib.Path(out_dir_env)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    target_path = output_dir / "entry.txt"
    target_path.write_text(content, encoding="utf-8")
    
    print(str(target_path))
    print(len(content))
    
    # Best effort write to /output if different
    default_dir = pathlib.Path("/output")
    if output_dir.resolve() != default_dir.resolve():
        try:
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
