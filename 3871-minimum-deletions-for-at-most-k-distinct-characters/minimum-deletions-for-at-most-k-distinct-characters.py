from collections import defaultdict
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashmap=defaultdict(int)
        ans=0 

        for ch in s:
            hashmap[ch]+=1
        
        hashmap=dict(sorted(hashmap.items(), key=lambda item:item[1]))
        
        while len(hashmap) > k:
            lowest_char = next(iter(hashmap))
            ans += hashmap.pop(lowest_char)
        
        return ans



        