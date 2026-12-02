import operator
from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def get_contribution(op) -> int:
            n = len(nums)
            left = [-1] * n
            right = [n] * n
            stack = []

            for i, num in enumerate(nums):
                while stack and op(nums[stack[-1]], num):
                    right[stack.pop()] = i
                if stack:
                    left[i] = stack[-1]
                stack.append(i)

            return sum(
                num * (i - left[i]) * (right[i] - i)
                for i, num in enumerate(nums)
            )

        # Sum of subarray maximums minus sum of subarray minimums
        max_sum = get_contribution(operator.lt)
        min_sum = get_contribution(operator.gt)
        return max_sum - min_sum
