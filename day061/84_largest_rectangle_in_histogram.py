from typing import List


class Solution:

  def largestRectangleArea(self, heights: List[int]) -> int:
    stack = []  # Stores indices of bars in increasing height order
    max_area = 0
    # Append a 0 height at the end to flush out all remaining bars in the stack
    heights.append(0)

    for i, h in enumerate(heights):
      while stack and heights[stack[-1]] > h:
        height = heights[stack.pop()]
        # If stack is empty, the popped bar was the smallest so far,
        # so its width spans from index 0 to i - 1 (which is width i)
        width = i if not stack else i - stack[-1] - 1
        max_area = max(max_area, height * width)

      stack.append(i)

    # Restore original array (good practice)
    heights.pop()
    return max_area
