class Solution(object):
    def replaceElements(self, arr):
        right=-1
        for i in range(len(arr)-1,-1,-1):
            curr=arr[i]
            arr[i]=right
            if curr>right:
                right=curr
        return arr
        '''n=len(arr)

        for i in range(len(arr)-1):
            s=arr[i+1:]
            max=s[0]
            for j in range(1,len(s)):
                if s[j]>max:
                    max=s[j]
            arr[i]=max
        arr[n-1]=-1
        return arr'''


