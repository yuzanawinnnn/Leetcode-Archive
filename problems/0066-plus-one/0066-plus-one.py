class Solution(object):
    def plusOne(self, digits):
        ans = str( int ("".join(str(x) for x in digits)) +1 )
        digits =[]
        for i in range(len(ans)):
                digits.append(int(ans[i]))


        return digits