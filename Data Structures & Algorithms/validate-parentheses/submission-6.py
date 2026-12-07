class Solution:
    def isValid(self, s: str) -> bool:
        array = []
        closetopen = {
        ')':'(',
        '}':'{',
        ']':'['
        }

        for c in s:
            if c in closetopen:
                if array and array[-1] == closetopen[c]:
                    array.pop()
                else:
                    return False
            else:
                array.append(c)
        
        return len(array) == 0
       

        

            

                

        