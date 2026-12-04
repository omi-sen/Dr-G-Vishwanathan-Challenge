from collections import deque
from typing import List


class Solution:

  def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
    dq = deque()  # Stores indices of elements in decreasing order of value
    res = []

    for i, num in enumerate(nums):
      # 1. Remove indices that are outside the current window
      if dq and dq[0] <= i - k:
        dq.popleft()

      # 2. Maintain decreasing order by removing smaller elements from the back
      while dq and nums[dq[-1]] < num:
        dq.pop()

      # 3. Add current index to the deque
      dq.append(i)

      # 4. Append the current window's maximum to the result once the first window is full
      if i >= k - 1:
        res.append(nums[dq[0]])

    return res