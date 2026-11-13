class Solution:
    def isPalindrome(self, x: int) -> bool:

        # No string convertion
        # use // and % get first and last digit

        if x < 0: return False

        div = 1

        while x//div >= 10:
            div*=10
        
        while x:
            right = x % 10
            left = x //div
            if right !=left:
                return False

            x%=div
            x//=10
            

            div/=100

        return True

        
        # O(n) space
        x_str = str(x)
        left, right = 0, len(x_str)-1

        while left < right:
            if x_str[left] != x_str[right]:
                return False
            left +=1
            right -=1
        return True
        # Time complexity o(1/2n)
        # Space complexity o(1)



        # int_str = str(x)
        # mid = int(len(int_str)/2)
        # out = True
        # for i in range(0,mid):
        #     if int_str[i] != int_str[-1-i]:
        #         out = False
        # return out