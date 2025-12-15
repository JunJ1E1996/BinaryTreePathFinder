from src.tree import BinaryTree
from src.core import PathFinder

def main():
    print("請輸入 Binary Tree（以 , 分隔，空節點留空）")
    nodes = input("Tree: ").strip()

    tree = BinaryTree(nodes)
    finder = PathFinder(tree)

    print("請輸入起點與終點節點")
    start = input("Start node: ").strip()
    end = input("End node: ").strip()

    try:
        path = finder.find_path(start, end)
        print("移動路線: ", "-->".join(path) if path else "(無需移動)")
    except ValueError as e:
        print("錯誤：", e)

if __name__ == "__main__":
    main()