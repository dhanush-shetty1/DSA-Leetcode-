class Solution:
    def replaceDigits(self, s: str) -> str:
        temp=list(s)

        for i in range(1,len(s)):
            if s[i].isdigit():
                temp[i]=chr(ord(s[i-1])+int(s[i]))
        
        return "".join(temp)
        
