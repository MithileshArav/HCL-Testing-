# Problem: Length of Last Word
# Platform: LeetCode #58
# Difficulty: Easy
# Concept: Strings, Strip
#
# Given a string of words separated by spaces, return the
# length of the last word. Trailing spaces are ignored.

def length_of_last_word(s):
    return len(s.rstrip().split()[-1])

if __name__ == "__main__":
    print(length_of_last_word("Hello World"))              # 5
    print(length_of_last_word("   fly me   to   the moon  "))  # 4
    print(length_of_last_word("luffy is still joyboy"))    # 6
