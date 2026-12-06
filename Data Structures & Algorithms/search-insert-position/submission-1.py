class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = r + l //2

            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        if nums[m] < target:
            return m + 1
        elif nums[m] > target and m == 0:
            return m
        return m - 1
