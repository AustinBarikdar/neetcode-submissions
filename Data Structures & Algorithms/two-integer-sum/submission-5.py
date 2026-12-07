class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]: 
        numHashmap = dict()
        numSubtracted = None
        for i,v in enumerate(nums):
            numHashmap[v] = i

        for i,v in enumerate(nums):
            differnce = target -  nums[i]
            if differnce in numHashmap and numHashmap[differnce] != i:
                return [i,numHashmap[differnce]]
        return None