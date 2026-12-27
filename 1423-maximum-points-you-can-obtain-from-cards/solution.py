class Solution(object):
    def maxScore(self, cardPoints, k):
        lsum,rsum,maxsum=0,0,0
        for i in range (k):
            lsum=lsum+cardPoints[i]
        maxsum=lsum
        ridx=len(cardPoints)-1
        for i in range (k-1,-1,-1): #-1 only then 0idx will be included
            lsum=lsum-cardPoints[i]
            rsum=rsum+cardPoints[ridx]
            ridx=ridx-1
            maxsum=max(maxsum,lsum+rsum)

        return maxsum

        