from typing import List

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}
        stack = []  # Monotonic decreasing stack
        
        # 1. Precompute the next greater element for every number in nums2
        for num in nums2:
            # While the current number is greater than the top of the stack,
            # we have found the next greater element for that stack top.
            while stack and num > stack[-1]:
                smaller_num = stack.pop()
                next_greater[smaller_num] = num
            stack.append(num)
            
        # 2. Look up the answers for nums1 (default to -1 if not found)
        return [next_greater.get(num, -1) for num in nums1]
