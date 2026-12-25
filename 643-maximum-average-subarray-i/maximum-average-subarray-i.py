class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        ans=float('-inf')
        n=len(nums)
        curr=0

        for i in range(n):
            curr+=nums[i]

            if i>=k-1:
                ans=max(ans,curr)
                curr-=nums[i-k+1]
        

        return ans/k

        