class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        ans=0
        hashmap=defaultdict(int)
        left=0

        for right in range(len(fruits)):
            hashmap[fruits[right]]+=1

            while len(hashmap)>2:
                hashmap[fruits[left]]-=1

                if hashmap[fruits[left]]==0:
                    del hashmap[fruits[left]]
                left+=1
        
            ans=max(ans,right-left+1)
        
        return ans


        