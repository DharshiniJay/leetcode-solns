class Solution(object):
    def missingNumber(self, nums):
        l=len(nums)
        for i in range(l+1):
            flag=0
            for j in nums:
                if i==j:
                    flag=1
                    break
            if(flag==0):     
                return (i)
                    
    


        