# Problem: Excel Sheet Column Title
# Platform: LeetCode #168
# Difficulty: Easy
# Concept: Math, Base Conversion, Strings
#
# Convert a column number to its Excel sheet column title.
# 1 → "A", 26 → "Z", 27 → "AA", 28 → "AB" ...
# This is like base-26 but 1-indexed (no zero).

def convert_to_title(n):
    result = ""
    while n:
        n -= 1                             # shift to 0-indexed
        result = chr(n % 26 + ord('A')) + result
        n //= 26
    return result

if __name__ == "__main__":
    print(convert_to_title(1))    # "A"
    print(convert_to_title(26))   # "Z"
    print(convert_to_title(27))   # "AA"
    print(convert_to_title(28))   # "AB"
    print(convert_to_title(701))  # "ZY"
