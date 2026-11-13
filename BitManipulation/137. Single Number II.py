class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        one = 0
        two = 0

        for i in nums:
            one = one ^i & ~two
            two = two ^i & ~one

        return one

# number AND ~(number) = 0
# number XOR number = 0
# number XOR 0 = number
# there two bucket:
# Add bucket two first bucket if number is not in bucket 1 and 2
# Remove number from bucket one if another same number enter and add number two bucket two
# If number enter third time, remove it out from bucket 2

# ^ XOR
# and 和 not（逻辑运算符），而不是 & 和 ~（位运算符）
# 1. XOR (^) toggles bits
# - 0 ^ 1 = 1 ： 0 xor 还是number自己
# - 1 ^ 1 = 0 ： number xor number = 0 clear
# - Flips a bit between 0 and 1.
# 2. AND (&) masks bits
# - n & 0 = 0 → Clear bits.
# - n & 1 = n → Preserve the bit (when n is a single bit).
# - Used to selectively preserve or clear bits.
# 3. NOT (~) inverts bits
# - ~0 = -1 (Python integer semantics).
# - n & ~mask → Clear bits wherever mask has 1s.