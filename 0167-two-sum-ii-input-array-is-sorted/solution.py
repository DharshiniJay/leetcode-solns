class Solution(object):
    def twoSum(self, numbers, target):
        l,s=0,0
        r=len(numbers)-1
        z=[]
        while(l<r):
            s=numbers[l]+numbers[r]
            if s==target:
                return [l+1,r+1]
            elif s<target:
                l+=1
            else:
                r=r-1        
        return z
