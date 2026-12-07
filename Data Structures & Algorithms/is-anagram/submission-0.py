class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        FirstStringLen, SecondStringLen = len(s),len(t)

        if (FirstStringLen != SecondStringLen):
            return False
        
        Dictonary1,Dictonary2 = dict(),dict()

        for Letter1,Letter2 in zip(s,t):
            if Letter1 in Dictonary1:
                Dictonary1[Letter1] += 1
            else:
                Dictonary1[Letter1] = 1

            if Letter2 in Dictonary2:
                Dictonary2[Letter2] += 1
            else:
                Dictonary2[Letter2] = 1
        
        
        for _,letter in enumerate(Dictonary1):
           
            if letter not in Dictonary2:
                return False
            
            if Dictonary2[letter] > Dictonary1[letter]:
                return False
        
        return True
            

        