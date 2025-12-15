from src.tree import BinaryTree
from src.core import PathFinder

def main():
    tree = BinaryTree("A,B,C,,D,E,F,,,,,,,G")
    finder = PathFinder(tree)
    print(finder.find_path("B", "F"))

if __name__ == "__main__":
    main()