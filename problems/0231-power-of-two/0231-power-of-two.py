class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        import math
        ans = n 
        found = False
        i = 0
        while found == False and math.pow(2,i) <= n:
            if(math.pow(2,i) == n):
                found = True
            i = i + 1
        if(found == True):
            return True
        else:
            return False