from collections import deque
from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        max_width = 0
        # Queue stores tuples of (node, normalized_index)
        queue = deque([(root, 0)])
        
        while queue:
            level_length = len(queue)
            # The first node's index at the current level
            _, level_start = queue[0]
            
            for i in range(level_length):
                node, idx = queue.popleft()
                
                # Normalize index to prevent large integer overhead
                norm_idx = idx - level_start
                
                if node.left:
                    queue.append((node.left, 2 * norm_idx))
                if node.right:
                    queue.append((node.right, 2 * norm_idx + 1))
            
            # norm_idx at the end of the loop belongs to the last node of this level
            max_width = max(max_width, norm_idx + 1)
            
        return max_width
