from typing import Dict, List

class BinaryTree:
    def __init__(self, raw: str) -> None:
        self.nodes: List[str] = raw.split(",")
        self.pos: Dict[str, int] = {
            value: idx
            for idx, value in enumerate(self.nodes)
            if value != ""
        }

    def index_of(self, node: str) -> int:
        if node not in self.pos:
            raise ValueError(f"Node '{node}' not found in tree")
        return self.pos[node]
        
    @staticmethod
    def parent(index: int) -> int:
        return (index - 1) // 2
    
        