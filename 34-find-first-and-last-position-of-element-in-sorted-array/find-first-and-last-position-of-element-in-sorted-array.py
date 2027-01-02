class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def lowerbound():
            left=0
            right=len(nums)-1
            lb=len(nums)

            while left<=right:
                mid=(left+right)//2

                if nums[mid]>=target:
                    lb=mid
                    right=mid-1
                else:
                    left=mid+1
            
            return lb
        
        def upperbound():
            left=0
            right=len(nums)-1
            ub=len(nums)

            while left<=right:
                mid=(left+right)//2

                if nums[mid]>target:
                    ub=mid
                    right=mid-1
                else:
                    left=mid+1
            
            return ub

        first=lowerbound()

        if first==len(nums) or nums[first]!=target:
            return [-1,-1]
        
        second=upperbound()-1

        return [first,second]

        
        