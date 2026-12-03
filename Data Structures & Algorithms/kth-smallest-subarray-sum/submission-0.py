class Solution:
    def kthSmallestSubarraySum(self, nums: List[int], k: int) -> int:
        l,r = min(nums), sum(nums)

        while l <= r:
            mid = (l + r) // 2

            if self.count_subarray(nums,mid) >= k:
                r = mid - 1
            else:
                l = mid + 1

        return l 




    def count_subarray(self,nums, candidate):
        left = total = count = 0 
        for right, value in enumerate(nums):
            total += nums[right]
            while total > candidate:
                total -= nums[left]
                left += 1
            count += right - left + 1
        return count

                
        