from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap=defaultdict(int)

        for num in nums:
            hashmap[num]+=1
        b=sorted(hashmap.items(),key=lambda x:x[1],reverse=True)[:k]
        return [x[0] for x in b]
        