class Solution:
    def reverse(self, x: int) -> int:
        rev=0
        if x<0:
            sign =-1
            x=-x
        else:
            sign=1
    
        while x!=0:
            rem=x%10
            x//=10
            if rev > (2**31 - 1) // 10:
                return 0

            if rev == (2**31 - 1) // 10 and rem > 7:
                return 0
            rev=rev*10+rem
            
            
        return sign * rev
        