class Solution(object):
    def searchInsert(self, nums, target):
        found = False
        i = 0
        while found == False and i<len(nums):
            if(target == nums[i]):
                found = True
                res = i
            i = i +1
        if(found == False):
            nums.append(target)
            nums.sort()
            res = nums.index(target)
        return res