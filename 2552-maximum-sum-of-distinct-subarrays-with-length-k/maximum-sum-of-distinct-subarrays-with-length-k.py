class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        curr=0
        ans=0
        hashmap=defaultdict(int)
        left=0

        for right in range(len(nums)):
            curr+=nums[right]
            hashmap[nums[right]]+=1

            if right-left+1>k:
                curr-=nums[left]
                hashmap[nums[left]]-=1

                if hashmap[nums[left]]==0:
                    del hashmap[nums[left]]
                
                left+=1
            
            if right-left+1==k and len(hashmap)==k:
                ans=max(ans,curr)
        return ans

        



