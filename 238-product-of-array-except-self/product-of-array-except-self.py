class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero=0
        prod=1
        n=len(nums)

        for num in nums:
            if num!=0: prod*=num
            else: zero+=1
        

        if zero>1: return [0 for _ in range(n)]

        if zero==0:
            return [prod//v for v in nums]
        else:
            return [0 if v!=0 else prod for v in nums]