class Solution(object):
    def majorityElement(self, nums):
        l=len(nums)
        a=l//2
        b=set(nums)
        for i in b:
            c=nums.count(i)
            if c>a:
                return i
                break

        