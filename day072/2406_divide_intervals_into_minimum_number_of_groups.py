import heapq
from typing import List

class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        # Sort intervals by start time
        intervals.sort(key=lambda x: x[0])
        
        # Min-heap to store the end time of the latest interval in each group
        min_heap = []
        
        for start, end in intervals:
            # If the earliest ending group finishes before the current interval starts,
            # reuse that group by removing its old end time
            if min_heap and min_heap[0] < start:
                heapq.heappop(min_heap)
            
            # Push the current interval's end time into the heap
            heapq.heappush(min_heap, end)
            
        # The size of the heap represents the total number of groups needed
        return len(min_heap)
