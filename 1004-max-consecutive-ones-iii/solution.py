class Solution(object):
    def longestOnes(self, nums, k):
        r=0
        l=0
        c=0
        maxlen=0
        while(r<len(nums)):
            if(nums[r]==0):
                c=c+1
            
            while(c>k):
                if (nums[l]==0):
                    c=c-1
                l=l+1
            maxlen=max(maxlen, r-l+1)
            r=r+1
            
        return maxlen
        