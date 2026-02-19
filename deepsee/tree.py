from deepsee.backend import get_dependencies_apt

def print_tree_recursive(package, prefix="", visited=None, is_last=True, is_root=True):
    if visited is None:
        visited = set()

    # Print current node
    if is_root:
        print(package)
    else:
        connector = "└── " if is_last else "├── "
        if package in visited:
            print(prefix + connector + package + ' (already shown)')
            return
        print(prefix + connector + package)

    # Prevent infinite loops
    # if package in visited:
    #     return
    visited.add(package)

    dependencies = get_dependencies_apt(package) or []

    # Filter out virtual packages like <debconf-2.0>
    dependencies = [d for d in dependencies if not d.startswith("<")]

    for i, dep in enumerate(dependencies):
        last_child = i == len(dependencies) - 1

        # IMPORTANT: build new prefix based on CURRENT node's is_last
        if is_root:
            new_prefix = ""
        else:
            new_prefix = prefix + ("    " if is_last else "│   ")

        print_tree_recursive(dep, new_prefix, visited, last_child, False)
