class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product=1
        zeros=0
        zeroindex=-1
        for i in range(len(nums)):
            if nums[i]==0:
                zeros+=1
                zeroindex=i
            else:
                product=product*nums[i]
        res=[0]*len(nums)
        if(zeros==0):
            for i in range(len(nums)):
                res[i]=product//nums[i]
        elif(zeros==1):
            res[zeroindex]=product
        return res
        