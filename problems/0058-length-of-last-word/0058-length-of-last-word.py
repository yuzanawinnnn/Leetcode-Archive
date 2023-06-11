class Solution(object):
    def lengthOfLastWord(self, s):
        ss = s.split(" ")
        i = len(ss)-1
        found = False
        while found == False:
            if(ss[i] !=''):
                last = ss[i]
                found = True
            i = i -1
        ans = len(last)
        return ans