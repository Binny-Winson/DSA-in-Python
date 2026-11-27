# Solving fibonacci using OOP

# time complexity: O(2^n)
# Space complexity: O(n)

class Solution:
    def __init__(self, val: int) -> None:
        self.val = val

    def fibonacci(self, n: int | None = None) -> int:
        if n == None:
            n = self.val
        if n == 0:
            return 0
        if n == 1:
            return 1
        return self.fibonacci(n - 2) + self.fibonacci(n - 1)


value = Solution(8)
print(value.fibonacci())
