class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        ans=0
        left=0

        for right in range(len(nums)):
            if nums[right]==0:
                left=right+1
            ans=max(ans,right-left+1)
        return ans
        