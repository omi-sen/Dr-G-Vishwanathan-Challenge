import heapq

class MedianFinder:

    def __init__(self):
        # Max-heap for the smaller half of numbers (stored as negatives)
        self.small = []
        # Min-heap for the larger half of numbers
        self.large = []

    def addNum(self, num: int) -> None:
        # 1. Push to max-heap (small), then move its largest element to min-heap (large)
        #    to ensure every element in `small` is <= every element in `large`.
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # 2. Rebalance so `small` always has either the same number of elements as `large`
        #    or at most 1 extra element.
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        # If odd total elements, `small` holds the exact middle element
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        
        # If even total elements, average the tops of both heaps
        return (-self.small[0] + self.large[0]) / 2.0
