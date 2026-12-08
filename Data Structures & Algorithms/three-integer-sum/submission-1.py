class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        hashmap = {}
        finalArray = []

        seen_triplets = set() 

    
        for i, num in enumerate(nums):
            hashmap[num] = i

        start = 0
        end = len(nums) - 1

        while start < len(nums) - 1:
            target = -(nums[start] + nums[end])  

            if target in hashmap and hashmap[target] > end:
                triplet = tuple(sorted([nums[start], nums[end], target]))
            
                if triplet not in seen_triplets:
                    finalArray.append(list(triplet))
                    seen_triplets.add(triplet)

       
            if end <= start + 1:
                start += 1
                end = len(nums) - 1
            else:
                end -= 1

        return finalArray

            
        

        