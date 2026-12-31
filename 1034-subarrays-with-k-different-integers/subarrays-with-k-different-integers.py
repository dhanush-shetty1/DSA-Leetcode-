class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def atmost(k):
            hashmap=defaultdict(int)
            left=0
            ans=0

            for right in range(len(nums)):
                hashmap[nums[right]]+=1

                while len(hashmap)>k:
                    hashmap[nums[left]]-=1
                    if hashmap[nums[left]]==0:
                        del hashmap[nums[left]]
                    left+=1

                ans+=right-left+1
            return ans
        return atmost(k)-atmost(k-1)
        

        