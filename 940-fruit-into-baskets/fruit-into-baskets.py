class Solution:
    def totalFruit(self, nums: list[int]) -> int:
        ans=0
        hashmap=defaultdict(int)
        left=0

        for right in range(len(nums)):
            hashmap[nums[right]]+=1

            while len(hashmap)>2:
                hashmap[nums[left]]-=1

                if hashmap[nums[left]]==0:
                    del hashmap[nums[left]]
                
                left+=1

            ans=max(ans,right-left+1)
        return ans

        