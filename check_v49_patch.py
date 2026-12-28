import pathlib, py_compile, sys
root = pathlib.Path(__file__).resolve().parent
errors = []
for p in sorted(root.rglob("*.py")):
    try:
        py_compile.compile(str(p), doraise=True)
    except py_compile.PyCompileError as e:
        errors.append(f"{p}: {e}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("V4.9 patch syntax check PASSED")
