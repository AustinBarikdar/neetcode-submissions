class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        tempDict = dict()
        for i in nums:
            if i in tempDict:
                tempDict[i] += 1
            else:
                tempDict[i] = 1
        newDict = dict(sorted(tempDict.items(), key=lambda item: item[1], reverse = True)).keys()
        
        returnList = list()
        for i,v in enumerate(newDict):
            if i < k:
                returnList.append(v)
        return returnList