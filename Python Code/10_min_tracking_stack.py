# Problem: Min-Tracking Stack Implementation
# Platform: HackerRank
# Concept: Stack Design, O(1) getMin
#
# Design a stack that supports push, pop, top, and getMin
# all in O(1) time using an auxiliary min-stack.

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        min_val = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(min_val)

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return self.min_stack[-1]

if __name__ == "__main__":
    ms = MinStack()
    ms.push(5)
    ms.push(3)
    ms.push(7)
    print("Top:", ms.top())        # 7
    print("Min:", ms.get_min())    # 3
    ms.pop()
    print("After pop - Min:", ms.get_min())  # 3
    ms.pop()
    print("After pop - Min:", ms.get_min())  # 5
