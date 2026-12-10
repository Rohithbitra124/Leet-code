class Solution:
    def isPalindrome(self, x: int) -> bool:
        rev=0
        ov=x
        while x>0:
            d=x%10
            x=x//10
            rev=d+rev*10
        if rev==ov:
            return True
        else:
            return False
    
        
        