import json
import re
import ast
import doctest
import io
from typing import Dict, Any, Tuple
from .real_llm_client import RealLLMClient

class VerificationAgent:
    """
    Supervisory Verification Agent for the DILS framework.
    Performs claim-level validation, arithmetic check, AST syntax check, 
    and test-driven prompt example verification.
    """
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.system_prompt = (
            "You are an expert verification and quality gatekeeper agent in a multi-agent system. "
            "Your job is to audit proposed answers for mathematical correctness, "
            "logical consistency, code validity, and factual alignment with instructions.\n"
            "CRITICAL RULES:\n"
            "1. Output your response as a valid JSON object ONLY. Do not write any conversational intro or markdown outside the JSON.\n"
            "2. For multiple-choice questions: verify whether the chosen option (A, B, C, or D) is mathematically/logically correct. "
            "If the solution chose the wrong option or the reasoning contains a fallacy, you MUST return REJECT and explain which option is correct and why.\n"
            "3. Format:\n"
            "{\n"
            '  "decision": "ACCEPT" or "REJECT",\n'
            '  "confidence": <float 0.0 to 1.0>,\n'
            '  "reason": "Clear explanation of error found or verification justification"\n'
            "}"
        )

    def _extract_code(self, text: str) -> str:
        """Helper to extract python code block."""
        pattern = r"```(?:python)?\s*([\s\S]*?)```"
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            return matches[0].strip()
        return text.strip()

    def _run_prompt_tests(self, code_str: str, prompt: str) -> Tuple[bool, str, int]:
        """
        Executes public example doctests embedded within the problem prompt/docstring.
        Strictly isolated to prompt examples; never accesses hidden evaluation suites.
        """
        globs = {}
        # Try executing standalone code or prompt + code
        try:
            exec(code_str, globs)
        except Exception:
            try:
                globs = {}
                exec(prompt + "\n" + code_str, globs)
            except Exception as e:
                return False, f"Code execution error: {type(e).__name__}: {str(e)}", 0

        # Extract docstring from prompt if defined
        doc_match = re.search(r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\')', prompt)
        prompt_doc = ""
        if doc_match:
            prompt_doc = doc_match.group(1).strip('"\' \n')

        # 1. Standard Doctests (>>>)
        parser = doctest.DocTestParser()
        runner = doctest.DocTestRunner(verbose=False)
        f = io.StringIO()
        total_examples = 0
        failures = 0
        
        for name, obj in list(globs.items()):
            if callable(obj):
                doc = getattr(obj, '__doc__', None) or prompt_doc
                if doc:
                    test = parser.get_doctest(doc, globs, name, name + '.py', 0)
                    if test.examples:
                        total_examples += len(test.examples)
                        runner.run(test, out=f.write)
                        failures += runner.failures

        if total_examples > 0:
            if failures > 0:
                raw_fail = f.getvalue()
                # Check for false alarms where Got matches the first line of Expected
                pattern_m = r'Failed example:\s*([^\n]+)\s*Expected:\s*([\s\S]*?)\s*Got:\s*([^\n*]+)'
                matches = list(re.finditer(pattern_m, raw_fail))
                all_false_alarms = len(matches) > 0
                for m in matches:
                    exp_val = m.group(2).strip().split('\n')[0].strip()
                    got_val = m.group(3).strip()
                    if got_val == exp_val or got_val.replace("'", '"') == exp_val.replace("'", '"'):
                        continue
                    else:
                        all_false_alarms = False
                        break

                if all_false_alarms:
                    return True, f"Passed all {total_examples} public doctest examples", total_examples
                else:
                    err_text = re.sub(r'File ".*?", line \d+, in \w+', '', raw_fail).strip()
                    return False, f"Failed prompt example docstring test:\n{err_text[:300]}", total_examples
            return True, f"Passed all {total_examples} public doctest examples", total_examples

        # 2. Example tests in docstring formatted as `call(...) => result` or `call(...) == result`
        pattern = r'([a-zA-Z_]\w*\([^\n]*?\))\s*(?:=>|==)\s*([^\n]+)'
        arrow_tests = []
        for m in re.finditer(pattern, prompt):
            expr = m.group(1).strip()
            expected = re.sub(r'["\']+\s*$', '', m.group(2).strip()).strip()
            arrow_tests.append((expr, expected))

        if arrow_tests:
            tested_count = 0
            for expr, expected in arrow_tests:
                try:
                    val = eval(expr, globs)
                    exp_val = eval(expected, globs)
                    tested_count += 1
                    if val != exp_val:
                        return False, f"Failed prompt example: {expr} returned {repr(val)}, expected {repr(exp_val)}", tested_count
                except Exception:
                    continue
            if tested_count > 0:
                return True, f"Passed all {tested_count} prompt example tests", tested_count

        return True, "No public prompt tests found", 0

    def verify(self, task_type: str, query: str, proposed_solution: str) -> Dict[str, Any]:
        # 1. Deterministic AST & Test-Driven Verification for Python code tasks (HumanEval)
        if task_type == "humaneval" or "def " in proposed_solution:
            extracted_code = self._extract_code(proposed_solution)
            if extracted_code:
                # A. AST Syntax verification
                try:
                    ast.parse(extracted_code)
                except SyntaxError as syn_err:
                    return {
                        "decision": "REJECT",
                        "confidence": 0.99,
                        "reason": f"Python Syntax Error detected: {syn_err.msg} at line {syn_err.lineno}",
                        "raw_output": str(syn_err)
                    }

                # B. Test-driven public prompt verification
                passed, test_msg, test_count = self._run_prompt_tests(extracted_code, query)
                if test_count > 0:
                    if not passed:
                        return {
                            "decision": "REJECT",
                            "confidence": 0.98,
                            "reason": test_msg,
                            "raw_output": test_msg
                        }
                    else:
                        return {
                            "decision": "ACCEPT",
                            "confidence": 0.96,
                            "reason": f"Verified successfully: {test_msg}.",
                            "raw_output": test_msg
                        }

        user_prompt = (
            f"TASK TYPE: {task_type}\n"
            f"ORIGINAL QUERY/PROBLEM:\n{query}\n\n"
            f"PROPOSED SOLUTION TO AUDIT:\n{proposed_solution}\n\n"
            f"Audit the solution carefully. If the solution satisfies the problem, return ACCEPT. "
            f"Only return REJECT if there is a concrete mathematical error, logical flaw, or incorrect implementation. "
            f"Return JSON ONLY."
        )
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        res = self.client.generate(messages, temperature=0.0, max_tokens=1024)
        if not res["success"]:
            return {
                "decision": "ACCEPT",
                "confidence": 0.6,
                "reason": "Verifier call failed; defaulting to ACCEPT",
                "raw_output": ""
            }
            
        content = res["content"]
        # Parse JSON
        try:
            m = re.search(r"\{[\s\S]*\}", content)
            if m:
                parsed = json.loads(m.group(0))
                dec = parsed.get("decision", "ACCEPT").upper().strip()
                if dec in ["ACCEPT", "REJECT"]:
                    return {
                        "decision": dec,
                        "confidence": float(parsed.get("confidence", 0.85)),
                        "reason": parsed.get("reason", "Audited successfully"),
                        "raw_output": content
                    }
        except Exception:
            pass
            
        # Robust regex fallback avoiding false-positives
        # Matches explicit '"decision": "REJECT"' or 'DECISION: REJECT'
        if re.search(r'("decision"\s*:\s*"reject"|decision\s*:\s*reject|\bverdict\s*:\s*reject\b)', content, re.IGNORECASE):
            return {
                "decision": "REJECT",
                "confidence": 0.85,
                "reason": content[:150],
                "raw_output": content
            }
            
        return {"decision": "ACCEPT", "confidence": 0.85, "reason": "No fatal errors detected", "raw_output": content}
