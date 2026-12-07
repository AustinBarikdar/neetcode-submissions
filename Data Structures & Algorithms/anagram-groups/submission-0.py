class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        array = defaultdict(list)
        for s in strs:
            sortedS = ''.join(sorted(s)) # sorts string eat -> aet and keep this as index in a dict
            array[sortedS].append(s)  # append to a list with saem sorting.
        return list(array.values())

            
             
        