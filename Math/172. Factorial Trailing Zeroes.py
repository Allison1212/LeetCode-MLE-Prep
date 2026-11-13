class Solution:
    def trailingZeroes(self, n: int) -> int:
        # nbr of 10 -> nbr of 2 and nbr of 5-> nbr 5
        if n < 5:
            return 0
        count = 0

        for i in range(5,n+1,5):
            while i%5 == 0:
                i//=5
                count+= 1
        return count
        # time O(N) -> only several i run mutiple times like 5, 25, 125

        # Optimal: Count factors of 5 in n!
        # 1st iteration (n // 5): Count the first factor of 5.
        # 2nd iteration (n // 25): Count the extra 5 from multiples of 25.
        # 3rd iteration (n // 125): Count the extra 5 from multiples of 125.
        count = 0
        while n>0:
            n//=5
            count +=n
        return count
        # Time complexity O(log5n)
        # Space O(1)



        # # brute force 
        
        # mul = 1
        # for i in range(1,n+1):
        #     mul = mul * i

        # res = 0

        # while mul%10 == 0:
        #     mul = mul // 10
        #     res+=1
        
        # return res