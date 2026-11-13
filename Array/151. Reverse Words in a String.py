class Solution:
    def reverseWords(self, s: str) -> str:
        start = end = len(s) -1
        res = []

        while start >= 0:
            if s[start] == ' ':
                if start != end:
                    res.append(s[start+1:end+1])
                end = start-1
            start-=1

        if end >= 0:
            res.append(s[:end+1])

        return " ".join(res)

        # time complexity o(n)
        # Space complexity o(n)
        # o（1） space python string immutable 没法写出来，但思路就是我想的先revert each word 然后revert whole string 然后拿掉extra space


        

        # One pointer solution
        # A deque stands for Double-Ended Queue. It is a type of data structure that allows to add and remove elements from both ends efficiently.Allows fast insertion and deletion from both the front and rear ends.Works as both a queue (FIFO) and a stack (LIFO).
        stack = deque()

        start = -1
        i = 0

        while i <len(s):
            if i != " ":
                start = i
                i+=1 
                while i != " ":
                    i +=1
                stack.append(s[start:i])
        
        return " ".join(stack)