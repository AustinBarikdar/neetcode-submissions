class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap = dict()
        highestCount = 0
        
        for index in range(len(nums)):
            hashmap[nums[index]] = nums[index]

        for index, value in enumerate(hashmap):
            if (value - 1) not in hashmap:
                NoConsecutive = False  
                count = 1
                valueTemp = value
                while not NoConsecutive:
                    if (valueTemp + 1) in hashmap:
                        count += 1
                        valueTemp += 1
                    else:
                        NoConsecutive = True

                if count > highestCount:
                    highestCount = count
        
        return highestCount
        

                     

        

        

            

