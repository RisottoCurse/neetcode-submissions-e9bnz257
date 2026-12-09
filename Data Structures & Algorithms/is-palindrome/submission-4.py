class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        s = s.lower()

        while j > i:
            if s[i].isalnum() and s[j].isalnum():
                if s[i] == s[j]:
                    i += 1
                    j -= 1
                else:
                    return False

            if s[i].isalnum() == False:
                i+=1
            if s[j].isalnum() == False:
                j-=1
            
            
        return True
            


        