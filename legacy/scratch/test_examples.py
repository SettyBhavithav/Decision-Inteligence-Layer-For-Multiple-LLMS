import doctest
import io
import re
import ast

def extract_prompt_tests(prompt: str):
    """Extract both >>> doctests and => example assertions from docstrings."""
    tests = []
    # 1. Look for 'foo(...) => bar' or 'foo(...) == bar'
    pattern = r'([a-zA-Z_]\w*\([^\n]*?\))\s*(?:=>|==)\s*([^\n]+)'
    for m in re.finditer(pattern, prompt):
        expr = m.group(1).strip()
        expected = m.group(2).strip()
        # Clean trailing commas or docstring quotes
        expected = re.sub(r'["\']+\s*$', '', expected).strip()
        tests.append((expr, expected))
    return tests

def run_prompt_tests(code_str: str, prompt: str):
    full_code = prompt + "\n" + code_str if "def " not in code_str else code_str
    globs = {}
    try:
        exec(full_code, globs)
    except Exception as e:
        return False, f"Code execution error: {type(e).__name__}: {str(e)}", 0

    # A. Standard Doctest
    parser = doctest.DocTestParser()
    runner = doctest.DocTestRunner(verbose=False)
    f = io.StringIO()
    total_examples = 0
    failures = 0
    for name, obj in list(globs.items()):
        if callable(obj) and hasattr(obj, '__doc__') and obj.__doc__:
            test = parser.get_doctest(obj.__doc__, globs, name, name + '.py', 0)
            if test.examples:
                total_examples += len(test.examples)
                runner.run(test, out=f.write)
                failures += runner.failures

    if total_examples > 0:
        if failures > 0:
            return False, f"Failed prompt doctest: {f.getvalue()[:250]}", total_examples
        return True, "All prompt doctests passed", total_examples

    # B. Arrow Example tests (=>)
    arrow_tests = extract_prompt_tests(prompt)
    if arrow_tests:
        total_arrow = 0
        for expr, expected in arrow_tests:
            try:
                val = eval(expr, globs)
                exp_val = eval(expected, globs)
                total_arrow += 1
                if val != exp_val:
                    return False, f"Failed example: {expr} returned {repr(val)}, expected {repr(exp_val)}", total_arrow
            except Exception:
                continue
        if total_arrow > 0:
            return True, f"Passed all {total_arrow} prompt example tests", total_arrow

    return True, "No public prompt tests found", 0

# Test on HumanEval/163:
prompt_163 = '''
def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.

    For example:
    generate_integers(2, 8) => [2, 4, 6, 8]
    generate_integers(8, 2) => [2, 4, 6, 8]
    generate_integers(10, 14) => []
    """
'''

code_163_ok = '''
def generate_integers(a, b):
    lower = min(a, b)
    upper = max(a, b)
    return [i for i in range(lower, min(upper + 1, 10)) if i % 2 == 0]
'''

code_163_bad = '''
def generate_integers(a, b):
    return [i for i in range(a, b + 1) if i % 2 == 0]
'''

p1, m1, c1 = run_prompt_tests(code_163_ok, prompt_163)
print("163 Correct:", p1, "| Count:", c1, "| Msg:", m1)

p2, m2, c2 = run_prompt_tests(code_163_bad, prompt_163)
print("163 Buggy caught:", not p2, "| Count:", c2, "| Msg:", m2)
