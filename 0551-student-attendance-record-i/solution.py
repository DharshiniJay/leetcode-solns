class Solution(object):
    def checkRecord(self, s):
        a=0
        l=0
        for i in s:
            if i=='A':
                a+=1
            if i=='L':
                l+=1
        for i in range(len(s)-2):
            if s[i]==s[i+1]==s[i+2] and s[i]=='L':
                return False
        if a<2:
            return True
        else:
            return False
        