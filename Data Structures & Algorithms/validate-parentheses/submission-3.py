class Solution:
    def isValid(self, s: str) -> bool:
        array = []

        if s == []:
            return False

        for i in range(len(s)):
            array.append(s[i])
            
           
            if s[i] == ')':
                array.pop()
                if array == []:
                    return False

                if not array.pop() in '(':
                    return False
            elif s[i] == ']':
                array.pop()
                if array == []:
                    return False
                if not array.pop() in '[':
                    return False
            elif s[i] == '}':
                array.pop()
                if array == []:
                    return False
                if not array.pop() in '{':
                    return False
        
        
        if array != []:
            return False
        else:
            return True

            

                

        