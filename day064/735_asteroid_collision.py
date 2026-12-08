class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        
        for ast in asteroids:
            # Collision occurs only when the stack top moves right (+) 
            # and the current asteroid moves left (-)
            while stack and ast < 0 < stack[-1]:
                if stack[-1] < -ast:
                    # Top asteroid is smaller and explodes; keep checking
                    stack.pop()
                    continue
                elif stack[-1] == -ast:
                    # Both asteroids are the same size; both explode
                    stack.pop()
                # Current asteroid explodes (either equal size or smaller)
                break
            else:
                # No collision occurred, or current asteroid destroyed all blockers
                stack.append(ast)
                
        return stack
