
class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        num = abs(x)
        rev = 0

        while num > 0:
            if rev > 214748364:      # rev*10 would cross the 32-bit limit
                return 0
            rev = rev * 10 + num % 10
            num = num // 10

        return rev * sign