def befitting_brackets(string):
    stack = []
    brackets = {"(": ")", "[": "]", "{": "}"}

    for char in string:
        if char in brackets:
            stack.append(
                brackets[char]
            )  # Push the expected closing bracket onto the stack
        else:
            if (
                stack and stack[-1] == char
            ):  # Check for unmatched closing bracket or wrong order
                stack.pop()
            else:
                return False
    return len(stack) == 0


# Test cases
print(befitting_brackets("(){}[](())"))  # -> True
print(befitting_brackets("({[]})"))  # -> True
print(befitting_brackets("[][}"))  # -> False
print(befitting_brackets("{[]}({}"))  # -> False
print(befitting_brackets("[]{}(}[]"))  # -> False
print(befitting_brackets("[]{}()[]"))  # -> True
print(befitting_brackets("]{}"))  # -> False
print(befitting_brackets(""))  # -> True
print(befitting_brackets("{[(}])"))  # -> False
