class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n=0
        l=[]
        for i in digits:
            n=n*10+i
        n=n+1
        while n>0:
            d=n%10
            n=n//10
            l.append(d)
        l.reverse()
        return l
        