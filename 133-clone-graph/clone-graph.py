from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        copy={}
        def dfs(node):
            if node in copy:
                return copy[node]
            clone=Node(node.val)
            copy[node]=clone
            for adj in node.neighbors:
                clone.neighbors.append(dfs(adj))
            return clone
        return dfs(node)

