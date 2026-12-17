import doctest
import io

def run_function_doctests(code_str, prompt=""):
    full_code = prompt + "\n" + code_str if "def " not in code_str else code_str
    globs = {}
    exec(full_code, globs)
    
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
    if failures > 0:
        return False, f.getvalue(), total_examples
    return True, "Passed all doctests", total_examples

code_ok = """
def concatenate(strings):
    \"\"\" Concatenate strings
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b'])
    'ab'
    \"\"\"
    return ''.join(strings)
"""
passed, msg, count = run_function_doctests(code_ok)
print("Correct code passed:", passed, "| Count:", count, "| Msg:", msg)

code_bad = """
def concatenate(strings):
    \"\"\" Concatenate strings
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b'])
    'ab'
    \"\"\"
    return 'broken'
"""
passed_bad, msg_bad, count_bad = run_function_doctests(code_bad)
print("Bad code caught:", not passed_bad, "| Failures reported:\n", msg_bad[:200])
