class Solution:
    def isPalindrome(self, s: str) -> bool:
        lowerString = s.lower()
        start = 0
        end = len(s)-1
        
        
        while start < end:
            CharIsNotAlnum = False
            if not lowerString[start].isalnum():
                CharIsNotAlnum = True
                start +=1
            elif not lowerString[end].isalnum():
                CharIsNotAlnum = True
                end -=1

            else:
                if lowerString[start] == lowerString[end]:
                    start += 1
                    end -=1
                else:
                    return False

        return True
        
