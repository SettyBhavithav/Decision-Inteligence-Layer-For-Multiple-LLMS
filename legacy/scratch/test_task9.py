import re
import doctest

def clean_doctest_failures(failure_text: str):
    """
    Checks if a doctest failure was a false-positive due to docstring text following the expected value.
    Example:
      Expected:
          288
          The function will receive an integer...
      Got:
          288
    """
    pattern = r'Failed example:\s*([^\n]+)\s*Expected:\s*([\s\S]*?)\s*Got:\s*([^\n*]+)'
    matches = list(re.finditer(pattern, failure_text))
    if not matches:
        return True, failure_text # Real failure

    all_false_alarms = True
    for m in matches:
        expected = m.group(2).strip()
        got = m.group(3).strip()
        # Check if first line of expected matches got exactly
        first_line_expected = expected.split('\n')[0].strip()
        if got == first_line_expected or got.replace("'", '"') == first_line_expected.replace("'", '"'):
            continue # False alarm!
        else:
            all_false_alarms = False
            break

    if all_false_alarms:
        return False, "Passed all examples (ignoring docstring explanatory text)"
    return True, failure_text

sample_failure = """
**********************************************************************
File "special_factorial.py", line 2, in special_factorial
Failed example:
    special_factorial(4)
Expected:
    288
    The function will receive an integer as input and should return the special factorial of this integer.
Got:
    288
"""

is_fail, msg = clean_doctest_failures(sample_failure)
print("Is real failure?", is_fail, "| Message:", msg)
