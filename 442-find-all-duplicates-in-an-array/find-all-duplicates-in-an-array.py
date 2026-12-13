class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        hashmap=defaultdict(int)
        ans=set()

        for num in nums:
            hashmap[num]+=1

        for num in nums:
            if hashmap[num]>1:
                ans.add(num)
        
        return list(ans)