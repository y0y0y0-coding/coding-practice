class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if target == nums[mid]:
                return mid

            if target < nums[mid]:
                right = mid
            else:
                left = mid + 1

        return left
