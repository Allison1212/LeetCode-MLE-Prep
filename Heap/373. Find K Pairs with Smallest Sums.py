class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        
        i,j = 0,0
        heap = []
        visit = set()
        res = []

        visit.add((0,0))

        heapq.heappush(heap,[nums1[i] + nums2[j],0,0])

        while k and heap:
            _,i,j = heapq.heappop(heap)

            res.append([nums1[i],nums2[j]])

            if i+1 < len(nums1) and ((i+1,j) not in visit):
                heapq.heappush(heap,[nums1[i+1] + nums2[j],i+1,j])
                visit.add((i+1,j))
            if j+1 < len(nums2) and ((i,j+1) not in visit):
                heapq.heappush(heap,[nums1[i] + nums2[j+1],i,j+1])
                visit.add((i,j+1))
            
            k-=1
        return res


        # Time complexity: 首先 会loop 起码k 次，每一次都会add 2个pair 到heap， heap pop 是 o（1） heapify 是o（k） （高度），但这里用的是heappush， heap的insert 是log（hight） 所以是log（k） 所以总的来说是 o（klogk）
        # space complexity 是o（2k） 一个heap 一个visit
        # 我之前的写法的gap是，没有存已经visit 过compare过的 数组


