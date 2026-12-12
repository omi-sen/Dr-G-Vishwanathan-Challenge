class Solution:
    def checkValidString(self, s: str) -> bool:
        low = 0   # Minimum possible unmatched '('
        high = 0  # Maximum possible unmatched '('
        
        for char in s:
            if char == '(':
                low += 1
                high += 1
            elif char == ')':
                low -= 1
                high -= 1
            else:  # char == '*'
                low -= 1   # Treat '*' as ')'
                high += 1  # Treat '*' as '('
                
            # Too many ')' encountered even if all '*' were '('
            if high < 0:
                return False
                
            # Unmatched '(' cannot be negative; clamp to 0 (treat '*' as empty)
            low = max(low, 0)
            
        return low == 0
