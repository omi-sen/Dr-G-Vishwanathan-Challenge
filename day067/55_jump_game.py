from typing import List


class Solution:

  def canJump(self, nums: List[int]) -> bool:
    max_reach = 0

    for i, jump in enumerate(nums):
      # If the current index is beyond our maximum reachable index, we are stuck
      if i > max_reach:
        return False

      # Update the farthest index we can reach from here
      max_reach = max(max_reach, i + jump)

      # Early exit if we can already reach or pass the last index
      if max_reach >= len(nums) - 1:
        return True

    return True
