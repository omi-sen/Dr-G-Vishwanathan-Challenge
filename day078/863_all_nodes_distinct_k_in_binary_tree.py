from collections import deque
from typing import List

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        # Step 1: Map each node to its parent using DFS
        parent_map = {}
        
        def map_parents(node, parent=None):
            if not node:
                return
            parent_map[node] = parent
            map_parents(node.left, node)
            map_parents(node.right, node)
            
        map_parents(root)
        
        # Step 2: BFS outward from the target node up to distance k
        queue = deque([(target, 0)])
        visited = {target}
        result = []
        
        while queue:
            curr, dist = queue.popleft()
            
            # Once we reach distance k, collect all nodes at this level
            if dist == k:
                result.append(curr.val)
                continue
            
            # Explore all 3 possible directions: left child, right child, and parent
            for neighbor in (curr.left, curr.right, parent_map[curr]):
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))
                    
        return result
