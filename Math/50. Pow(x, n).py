class Solution:
    def myPow(self, x: float, n: int) -> float:

        def help(x,abs_n):
            if x == 0:
                return 0
            if abs_n == 0:
                return 1

            res = self.myPow(x,abs_n//2)
            if abs_n % 2 == 0:
                return res*res
            else:
                return x*res*res

        res = help(x,abs(n))
        return res if n >0 else 1/res

        # 这个思路主要是  2^20 = 2^10 *  2^10， 2^10 = 2^5 *  2^5， 2^10 = 2* 2^4 *  2^4， 2^ 4 = 2^2 *  2^2， 2^2 = 2*2
        # 所以只要recursive 的solve sub problem， 这里要注意基数的处理 * x
        # 还有既然为了省时间，只要算一半就好了 算出 self.myPow(x,abs_n//2) * 自己就行 如果self.myPow(x,abs_n//2) * self.myPow(x,abs_n//2) 会超时






        # # 2^20 = 2^5 * 2^5* 2^5* 2^5
        


        # # # brute force
        # # res = 1
        # # if n > 0:
        # #     while n >0:
        # #         res *=x
        # #         n-=1
        # # elif n <0:
        # #     while n < 0:
        # #         res*=1/x
        # #         n+=1
        # # else:
        # #     return 1
        # # return res


        