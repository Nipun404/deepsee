import subprocess
import shutil


def get_backend():
    """
    Detect available package manager.
    Currently supports apt only.
    """
    if shutil.which("apt-cache"):
        return "apt"
    return None


def get_dependencies_apt(package):
    """
    Get direct dependencies of a package using apt-cache.
    """
    result = subprocess.run(
        ["apt-cache", "depends", package],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return []

    lines = result.stdout.split("\n")
    deps = []

    for line in lines:
        line = line.strip()
        if line.startswith("Depends:"):
            dep = line.split("Depends:")[1].strip()
            deps.append(dep)

    return deps
