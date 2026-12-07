class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictanory = dict()
        for i,v in enumerate(nums):
            if v in dictanory:
                dictanory[v] += 1
                return True
            else:
                 dictanory[v] = 1

        return False 

