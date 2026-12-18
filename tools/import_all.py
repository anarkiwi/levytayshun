"""Import every module of the installed levytayshun package, so an import of an undeclared
dependency fails: run in an environment holding the package and its declared dependencies
only.

``python -I tools/import_all.py``: tqdm progress over the modules, exit 1 on any failure.
"""

import importlib
import pkgutil
import sys

from tqdm import tqdm


def modules():
    """The dotted names of every module of the installed levytayshun package, ascending."""
    pkg = importlib.import_module("levytayshun")
    names = {"levytayshun"}
    for info in pkgutil.walk_packages(pkg.__path__, "levytayshun."):
        names.add(info.name)
    return sorted(names)


def main():
    """Import each module; print each failure and return 1 if any failed."""
    failed = []
    for name in tqdm(modules(), desc="import", unit="module"):
        try:
            importlib.import_module(name)
        except ImportError as e:
            failed.append((name, e))
    for name, e in failed:
        print(f"{name}: {e}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
