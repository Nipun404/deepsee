import sys
import platform
from deepsee.backend import get_backend
from deepsee.tree import print_tree_recursive


def main():
    # OS check
    if platform.system() != "Linux":
        print("DeepSee works only on Linux systems.")
        sys.exit(1)

    # Argument check
    if len(sys.argv) != 2:
        print("Usage: deepsee <package-name>")
        sys.exit(1)

    package = sys.argv[1]

    backend = get_backend()

    if backend != "apt":
        print("Unsupported package manager.")
        sys.exit(1)

    print_tree_recursive(package)


if __name__ == "__main__":
    main()
