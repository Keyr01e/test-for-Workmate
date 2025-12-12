def test_debug_paths():
    import sys, os
    print(">>> DEBUG TEST RUN")
    print("cwd =", os.getcwd())
    print("sys.path =", sys.path)
    print("modules =", list(sys.modules.keys())[:30])
