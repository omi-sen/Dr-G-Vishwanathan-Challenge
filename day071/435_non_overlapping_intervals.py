from typing import List

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # Sort intervals by their end time
        intervals.sort(key=lambda x: x[1])
        
        removals = 0
        prev_end = intervals[0][1]
        
        for start, end in intervals[1:]:
            if start >= prev_end:
                # No overlap: keep this interval and update prev_end
                prev_end = end
            else:
                # Overlap detected: remove the current interval
                removals += 1
                
        return removals
