class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        hashmap=defaultdict(int)
        ans=[]

        for num in nums:
            if hashmap[num]==1:
                ans.append(num)
            else:
                hashmap[num]+=1

        return list(set(ans))