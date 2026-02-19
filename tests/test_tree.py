import io
import sys
from deepsee.tree import print_tree_recursive

def test_simple_chain(monkeypatch):

    def fake_get_deps(pkg):
        data = {
            "A": ["B"],
            "B": ["C"],
            "C": []
        }
        return data.get(pkg, [])

    monkeypatch.setattr("deepsee.tree.get_dependencies_apt", fake_get_deps)

    captured = io.StringIO()
    sys.stdout = captured

    print_tree_recursive("A")

    sys.stdout = sys.__stdout__

    output = captured.getvalue()

    assert "A" in output
    assert "B" in output
    assert "C" in output

def test_shared_dependency(monkeypatch):

    def fake_get_deps(pkg):
        data = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D"],
            "D": []
        }
        return data.get(pkg, [])

    monkeypatch.setattr("deepsee.tree.get_dependencies_apt", fake_get_deps)

    captured = io.StringIO()
    sys.stdout = captured

    print_tree_recursive("A")

    sys.stdout = sys.__stdout__

    output = captured.getvalue()

    assert "D" in output
    assert "(already shown)" in output
def test_cycle(monkeypatch):

    def fake_get_deps(pkg):
        data = {
            "A": ["B"],
            "B": ["A"]
        }
        return data.get(pkg, [])

    monkeypatch.setattr("deepsee.tree.get_dependencies_apt", fake_get_deps)

    captured = io.StringIO()
    sys.stdout = captured

    print_tree_recursive("A")

    sys.stdout = sys.__stdout__

    output = captured.getvalue()

    assert "(already shown)" in output

def test_root_reappears(monkeypatch):
    """
    A -> B -> A
    Root should appear again as (already shown)
    """

    def fake_get_deps(pkg):
        data = {
            "A": ["B"],
            "B": ["A"],
        }
        return data.get(pkg, [])

    monkeypatch.setattr(
        "deepsee.tree.get_dependencies_apt",
        fake_get_deps
    )

    import io
    import sys

    captured = io.StringIO()
    sys.stdout = captured

    print_tree_recursive("A")

    sys.stdout = sys.__stdout__

    output = captured.getvalue()

    # Root printed once normally
    assert output.splitlines()[0] == "A"

    # Root appears again but marked
    assert "A (already shown)" in output
