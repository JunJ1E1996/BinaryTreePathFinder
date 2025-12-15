from typing import List
from .tree import BinaryTree

class PathFinder:
    def __init__(self, tree: BinaryTree) -> None:
        self.tree = tree
    
    def find_path(self, start: str, end: str) -> List[str]:
        start_idx = self.tree.pos[start]
        end_idx = self.tree.pos[end]

        # Step 1: 收集 start -> root 的所有祖先
        ancestors = set()
        cur = start_idx
        while True:
            ancestors.add(cur)
            if cur == 0:
                break
            cur = self.tree.parent(cur)
        
         # Step 2: 找共同祖先
        lca = end_idx
        while lca not in ancestors:
            lca = self.tree.parent(lca)

        # Step 3: start -> LCA
        path: List[str] = []
        cur = start_idx
        while cur != lca:
            path.append("上")
            cur = self.tree.parent(cur)

        # Step 4: LCA -> end
        down_path: List[str] = []
        cur = end_idx
        while cur != lca:
            parent = self.tree.parent(cur)
            if cur == parent * 2 + 1:
                down_path.append("左")
            else:
                down_path.append("右")
            cur = parent

        path.extend(reversed(down_path))
        return path
      