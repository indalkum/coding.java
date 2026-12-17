def longest_valid_parentheses(s: str) -> int:
    """
    Return the length of the longest well-formed parentheses substring.

    Time complexity: O(n)
    Space complexity: O(n)
    """
    stack = [-1]
    longest = 0

    for i, char in enumerate(s):
        if char == "(":
            stack.append(i)
        else:  # char == ")"
            stack.pop()

            if not stack:
                stack.append(i)
            else:
                longest = max(longest, i - stack[-1])

    return longest


if __name__ == "__main__":
    test_cases = [
        ("(()", 2),
        (")()())", 4),
        ("", 0),
    ]

    for value, expected in test_cases:
        result = longest_valid_parentheses(value)
        print(f'Input: s = "{value}"')
        print(f"Output: {result}")
        print(f"Expected: {expected}")
        print()
