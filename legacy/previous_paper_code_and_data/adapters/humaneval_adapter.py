import re
import sys
import subprocess
import tempfile
import os
from typing import Dict, Any, Tuple

class HumanEvalAdapter:
    """
    Adapter for official OpenAI HumanEval benchmark problems.
    Evaluates execution-based unit-test correctness (pass@1).
    """
    @staticmethod
    def format_prompt(task_spec: Dict[str, Any]) -> str:
        prompt = task_spec.get("prompt", "")
        entry = task_spec.get("entry_point", "")
        return (
            f"Complete the following Python function according to the docstring specifications.\n"
            f"Provide ONLY the function implementation code. Ensure function name is `{entry}`.\n\n"
            f"```python\n{prompt}\n```"
        )

    @staticmethod
    def extract_code(response_text: str, task_prompt: str, entry_point: str = "") -> str:
        """Extract Python code block from the LLM output."""
        if not response_text:
            return ""
            
        # Match ```python ... ```
        pattern = r"```(?:python)?\s*([\s\S]*?)```"
        matches = re.findall(pattern, response_text, re.IGNORECASE)
        code = ""
        if matches:
            if entry_point:
                for m in reversed(matches):
                    if f"def {entry_point}" in m:
                        code = m.strip()
                        break
            if not code:
                for m in reversed(matches):
                    if "def " in m:
                        code = m.strip()
                        break
            if not code:
                code = max(matches, key=len).strip()
        else:
            code = response_text.strip()

        # Normalize indentation if def was indented inside a bullet or markdown list
        lines = code.splitlines()
        def_indent = 0
        for line in lines:
            stripped = line.lstrip()
            if stripped.startswith("def "):
                def_indent = len(line) - len(stripped)
                break
        if def_indent > 0:
            new_lines = []
            for line in lines:
                if line.startswith(" " * def_indent):
                    new_lines.append(line[def_indent:])
                else:
                    new_lines.append(line.lstrip())
            code = "\n".join(new_lines)

        return code

    @staticmethod
    def evaluate(task_spec: Dict[str, Any], response_text: str, timeout_seconds: int = 5) -> Tuple[bool, str, str]:
        prompt = task_spec.get("prompt", "")
        test_code = task_spec.get("test", "")
        entry_point = task_spec.get("entry_point", "")
        
        extracted_code = HumanEvalAdapter.extract_code(response_text, prompt, entry_point=entry_point)
        
        typing_header = (
            "from typing import List, Dict, Tuple, Optional, Any, Union, Set, Iterable, Mapping\n"
            "import math\n"
            "import re\n"
        )
        # Combine prompt + implementation if implementation is just the body
        if f"def {entry_point}" not in extracted_code:
            full_program = f"{typing_header}\n{prompt}\n{extracted_code}\n\n{test_code}\ncheck({entry_point})\n"
        else:
            full_program = f"{typing_header}\n{extracted_code}\n\n{test_code}\ncheck({entry_point})\n"
            
        # Execute safely in isolated subprocess
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as temp:
            temp_path = temp.name
            temp.write(full_program)
            
        try:
            # Run in subprocess with safe timeout
            result = subprocess.run(
                [sys.executable, temp_path],
                capture_output=True,
                text=True,
                timeout=timeout_seconds
            )
            passed = (result.returncode == 0)
            err = result.stderr if not passed else "Unit tests passed successfully."
        except subprocess.TimeoutExpired:
            passed = False
            err = f"Execution timed out after {timeout_seconds} seconds."
        except Exception as e:
            passed = False
            err = str(e)
        finally:
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass
                    
        return passed, f"check({entry_point}) passed", (err[:200] if not passed else "pass@1")
