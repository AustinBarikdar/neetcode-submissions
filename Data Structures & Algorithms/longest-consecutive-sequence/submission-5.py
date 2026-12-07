class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNum = set(nums)
        highestCount = 0
        
        for value in setNum:
            if (value - 1) not in setNum:
                ValueTemp = value  
                count = 1

                while (ValueTemp + 1) in setNum:
                    ValueTemp += 1 
                    count += 1

                highestCount = max(count,highestCount)
        
        return highestCount
        

                     

        

        

            

