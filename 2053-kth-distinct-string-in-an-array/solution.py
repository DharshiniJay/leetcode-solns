class Solution(object):
    def kthDistinct(self, arr, k):
        s=set(arr)
        if len(s)==len(arr):
            for i in range(len(arr)):
                if (i+1)==k:
                    return arr[i]
        else:
            z=[]
            for i in arr:
                c=0
                for j in arr:
                    if i==j:
                        c+=1
                z.append(c)
            #y=list(s)
            p=0
            for i in range(len(z)):
                if z[i]==1 :
                    p+=1
                if p==k:
                    return arr[i]
                    break
        return ""








