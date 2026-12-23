class Solution(object):
    def minimumAverageDifference(self, nums):
        a = len(nums)
        total = sum(nums)
        b = 0
        diff = float('inf')
        p = 0

        for i in range(a):
            b += nums[i]

            left = b // (i+1)

            if i == a-1:
                right = 0
            else:
                right = (total-b) // (a-i-1)

            d = abs(left-right)

            if d < diff:
                diff = d
                p = i

        return p











    ''' a=len(nums)
        diff=float('inf')
        p=0
        b=0
        for i in range(a-1):
            b=b+nums[i]
            sum1=0
            c= a-(i+1)
        
            for j in range(i+1,a):
                sum1=sum1+nums[j]
            d=abs((b//(i+1))-(sum1// c))
      
            if d<diff:
                diff=d
                p=i
        tot=sum(nums)
        y=abs(tot//a) 
        if y<diff:
            diff=y
            p=a-1
        return p'''


        