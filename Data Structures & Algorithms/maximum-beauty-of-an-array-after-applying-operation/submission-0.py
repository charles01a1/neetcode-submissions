class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        max_result = 0
        nums.sort()

        for r in range(len(nums)):
            l,max_r = 0, r

            while l <= max_r:
                mid = (l + max_r ) // 2
                
                if abs(nums[r] - nums[mid]) <= (2*k):
                    max_r = mid - 1
                else:
                    l = mid + 1
            
            max_result = max(max_result, r - l + 1)

        return max_result
