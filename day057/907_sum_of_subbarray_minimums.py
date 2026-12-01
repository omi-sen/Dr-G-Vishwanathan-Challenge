from typing import List

class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        
        # left[i]: index of the previous smaller or equal element
        left = [-1] * n
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            left[i] = stack[-1] if stack else -1
            stack.append(i)
            
        # right[i]: index of the next strictly smaller element
        right = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            right[i] = stack[-1] if stack else n
            stack.append(i)
            
        # Calculate total contribution of each element
        ans = 0
        for i in range(n):
            count = (i - left[i]) * (right[i] - i)
            ans = (ans + arr[i] * count) % MOD
            
        return ans
