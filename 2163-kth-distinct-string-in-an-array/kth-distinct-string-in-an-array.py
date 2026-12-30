class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        ans=""
        hashmap=defaultdict(int)

        for ch in arr:
            hashmap[ch]+=1
        
        counter=0

        for i in range(len(arr)):
            if hashmap[arr[i]]==1:
                counter+=1
            if counter==k:
                return arr[i]
        
        return ans
        