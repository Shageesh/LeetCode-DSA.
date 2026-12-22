class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:

        # Sort the array
        nums.sort()

        # Binary search on possible distances
        l = 0
        r = nums[-1] - nums[0]

        while l < r:

            mid = (l + r) // 2

            # Two pointers
            left = 0
            count = 0

            for right in range(len(nums)):

                # Remove invalid pairs
                while nums[right] - nums[left] > mid:
                    left += 1

                # Count valid pairs ending at right
                count += right - left

            
            if count >= k:
                r = mid

            
            else:
                l = mid + 1

        return l