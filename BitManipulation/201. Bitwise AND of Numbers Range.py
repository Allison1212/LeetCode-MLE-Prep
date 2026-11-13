class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0

        while left != right:
            left >>= 1
            right >>= 1
            shift +=1
        
        return right << shift
        # Approach: Common Binary Prefix
        # 1. Find the common binary prefix of left and right.
        # 2. Differing lower bits become 0 after AND across the range.
        # 3. Right shift (>>) to find the prefix, then left shift (<<) to restore positions.

        # Time: O(log N), Space: O(1)