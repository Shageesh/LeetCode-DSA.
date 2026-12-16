class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        if nums[right]<target:
            return right+1
        if nums[left]>target:
            return left
        while left < right:
            mid = (left + right) // 2
            if nums[mid]==target or nums[mid]>target:
                right=mid
            # elif nums[mid]>target:
            #     right=mid-1
            else:
                left=mid+1
        return left