# Problem: Best Time to Buy and Sell Stock
# Platform: LeetCode #121
# Difficulty: Easy
# Concept: Greedy, Arrays, One Pass
#
# Find the maximum profit from a single buy-sell transaction.
# You must buy before you sell.

def max_profit(prices):
    min_price = float('inf')
    max_profit_val = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit_val:
            max_profit_val = price - min_price
    return max_profit_val

if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5  (buy at 1, sell at 6)
    print(max_profit([7, 6, 4, 3, 1]))     # 0  (prices only fall)
    print(max_profit([2, 4, 1]))           # 2  (buy at 2, sell at 4)
