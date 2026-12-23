class Solution(object):
    def replaceDigits(self, s):
        a="abcdefghijklmnopqrstuvwxyz"
        s=list(s)
        for i in range(1,len(s)):
            if s[i].isdigit():
                b=s[i-1]    #prev character
                c=a.index(b) #char's index from string defined
                d=c+int(s[i])    #shift performed
                s[i]=a[d]    #replace digit with char
        return "".join(s)

        