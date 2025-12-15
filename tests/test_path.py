from src.tree import BinaryTree
from src.core import PathFinder

def test_basic_path():
    tree = BinaryTree("A,B,C,,D,E,F,,,,,,,G")
    finder = PathFinder(tree)

    assert finder.find_path("B", "F") == ["上", "右", "右"]

def test_same_node():
    tree = BinaryTree("A,B,C")
    finder = PathFinder(tree)

    assert finder.find_path("A", "A") == []


def test_root_to_leaf():
    tree = BinaryTree("A,B,C,D,E,F,G")
    finder = PathFinder(tree)

    assert finder.find_path("A", "G") == ["右", "右"]
