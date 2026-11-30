class StockSpanner:

    def __init__(self):
        # Monotonic decreasing stack storing tuples of (price, span)
        self.stack = []

    def next(self, price: int) -> int:
        span = 1  # Start at 1 to include the current day
        
        # Pop previous prices <= current price and absorb their spans
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
            
        self.stack.append((price, span))
        return span
