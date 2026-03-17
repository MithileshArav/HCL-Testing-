# Problem: Validate Properly Nested Brackets
# Platform: HackerRank
# Concept: Stack
#
# Check if a string of brackets is properly nested and closed.

def validate_brackets(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in '({[':
            stack.append(ch)
        elif ch in ')}]':
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
    return len(stack) == 0

if __name__ == "__main__":
    print(validate_brackets("({[]})"))  # True
    print(validate_brackets("([)]"))    # False
    print(validate_brackets("{[]}"))    # True
    print(validate_brackets("(("))      # False
