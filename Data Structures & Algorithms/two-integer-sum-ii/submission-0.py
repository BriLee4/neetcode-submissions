class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1

        while l < r:
            comp = numbers[r] + numbers[l]
            if comp == target:
                return[l + 1, r + 1]
            elif comp < target:
                l += 1
            else:
                r -= 1
        return -1