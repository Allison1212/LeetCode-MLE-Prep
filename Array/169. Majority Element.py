class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        candiate = [0,0]

        for n in nums:
            if candiate[1] == 0:
                candiate = [n,1]
            else:
                if n == candiate[0]:
                    candiate[1]+=1
                else:
                    candiate[1]-=1
        return candiate[0]

        # Time complexity O(N)
        # Space complexity O(1)
        # Gap: 要看清楚定义不要想当然， 他定义的majority element： appears more than ⌊n / 2⌋不是让你找highest frequency
        # 所以cancellation 的方法能找打， 并且英文保证有所以不需要loop两边保留count
        # 我的brute force 可以 但 space o（n）

        # max_dic = dict()

        # for i in nums:
        #     if i not in max_dic.keys():
        #         max_dic[i] = 1
        #     else:
        #         max_dic[i] = max_dic.get(i) + 1
        
        # out = max(max_dic, key = max_dic.get)
        # return out