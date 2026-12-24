from collections import defaultdict, deque
from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        # Dictionary mapping column index -> list of (row, val) tuples
        col_table = defaultdict(list)
        # Queue stores (node, row, col)
        queue = deque([(root, 0, 0)])
        
        min_col = max_col = 0
        
        while queue:
            node, row, col = queue.popleft()
            
            if node:
                col_table[col].append((row, node.val))
                min_col = min(min_col, col)
                max_col = max(max_col, col)
                
                queue.append((node.left, row + 1, col - 1))
                queue.append((node.right, row + 1, col + 1))
                
        result = []
        # Iterate through columns from leftmost to rightmost
        for col in range(min_col, max_col + 1):
            # Sort primarily by row, secondarily by node value
            col_table[col].sort(key=lambda x: (x[0], x[1]))
            result.append([val for row, val in col_table[col]])
            
        return result
