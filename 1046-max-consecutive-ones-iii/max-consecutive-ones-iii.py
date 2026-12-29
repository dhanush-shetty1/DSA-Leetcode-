class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left=0
        ans=0
        counter=0

        for right in range(len(nums)):
            if nums[right]==0:
                counter+=1
            
            while counter>k:
                if nums[left]==0:
                    counter-=1
                left+=1
            ans=max(ans,right-left+1)

        return ans
        