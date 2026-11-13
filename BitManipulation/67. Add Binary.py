class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a = a[::-1]
        b = b[::-1]

        carry = 0
        res = []

        for i in range(max(len(a), len(b))):
            digit_a = int(a[i]) if i < len(a) else 0
            digit_b = int(b[i]) if i < len(b) else 0

            total = digit_a + digit_b + carry

            res.append(str(total % 2))
            carry = total // 2

        if carry:
            res.append('1')

        # Create list and then reverse will save space
        return ''.join(res[::-1])

        # Time complexity O(N)
        # Space complexity O(N)
        # Python string is immutable
        # Each change will create a new list 
        # 1+2+3+4+5+6...+N = N(N+1)/2 -> N^2
        # Space is not counting the number of list, is counting number of space
        


           




        # fill_length = max(len(a),len(b))

        # a_fill = a.zfill(fill_length)[::-1]
        # b_fill = b.zfill(fill_length)[::-1]

        # add_flag = False
        # out_string = ''
        # for a,b in zip(a_fill,b_fill):
        #     if add_flag:
        #         add_value = int(a)+ int(b) + 1
        #         if add_value >= 2:
        #             out_string = out_string + str(add_value-2)
        #         else:
        #              out_string = out_string + str(add_value)
        #              add_flag = False
        #     else:
        #         add_value = int(a)+ int(b)
        #         if add_value >= 2:
        #              out_string = out_string + str(add_value-2)
        #              add_flag = True
        #         else:
        #             out_string = out_string + str(add_value)
        
        # if add_flag:
        #     out_string = out_string + '1'
        
        # return out_string[::-1]
            