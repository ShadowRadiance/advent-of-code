import os


def debug(*args, **kwargs):  # type: ignore
    if "PYTEST_CURRENT_TEST" in os.environ:
        print(*args, **kwargs)  # type: ignore
