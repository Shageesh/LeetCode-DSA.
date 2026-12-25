class Solution:
    def nextGreaterElement(self, n: int) -> int:

        digits = list(str(n))

        # Step 1: Find pivot
        i = len(digits) - 2

        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1

        if i < 0:
            return -1

        # Step 2: Find next greater digit
        j = len(digits) - 1

        while digits[j] <= digits[i]:
            j -= 1

        # Step 3: Swap
        digits[i], digits[j] = digits[j], digits[i]

        # Step 4: Reverse the suffix
        digits[i + 1:] = reversed(digits[i + 1:])

        ans = int("".join(digits))

        # Check 32-bit integer limit
        if ans > 2**31 - 1:
            return -1

        return ans