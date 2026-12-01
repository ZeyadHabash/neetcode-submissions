class Solution:
    def findMin(self, nums: List[int]) -> int:
        end = nums[-1]  # min value so far

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right-left) // 2
            if nums[mid] > end:
                left = mid + 1
            elif nums[mid] < end:
                right = mid - 1
                end = nums[mid]
            else:
                return end

        return end