class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # we can use code from prev question
        deflectionPoint_val = nums[-1]  
        deflectionPoint_idx = len(nums) - 1

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right-left) // 2
            if nums[mid] > deflectionPoint_val:
                left = mid + 1
            elif nums[mid] < deflectionPoint_val:
                right = mid - 1
                deflectionPoint_val = nums[mid]
                deflectionPoint_idx = mid
            else:
                break

        # deflection point is where the rotation starts
    
        print(deflectionPoint_idx)

        if nums[-1] >= target:
            left = deflectionPoint_idx
            right = len(nums) - 1
        elif nums[0] <= target:
            left = 0
            right = deflectionPoint_idx - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                return mid
        return -1