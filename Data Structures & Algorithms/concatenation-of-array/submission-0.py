class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]: 
        length = len(nums)
        ans = [0] * (2 * length)
        for i, n in enumerate(nums):
            print(n)
            ans[i], ans[i + length] = n, n
            
        return ans