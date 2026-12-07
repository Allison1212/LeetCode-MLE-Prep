class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        visited = set()

        def dfs(substr):

            if substr in wordDict:
                return True
            elif substr in visited:
                return False
            else:
                for word in wordDict:
                    if len(word) <= len(substr):
                        if substr[:len(word)] == word: 
                            if dfs(substr[len(word):]):
                                return True
                            else:
                                visited.add(substr[len(word):])
                return False
        return dfs(s)

        # Time complexity: O(n^2)
        # Space complexity: O(n^2)
        # Gap: 
        # 1. DFS 遇到失败不要立即结束， only return when true， 所以还需要一层判断
        # 2. 重复搜索了已经失败了的sub string， 加一个memory 去check就好