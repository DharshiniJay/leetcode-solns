class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        l,r,maxlen,c=0,0,0,0
        while(r<len(nums)):
            if(nums[r]==0):
                c+=1
            while(c>0):
                if(nums[l]==0):
                    c=c-1
                l+=1
            maxlen=max(maxlen,r-l+1)
            r=r+1
        return maxlen