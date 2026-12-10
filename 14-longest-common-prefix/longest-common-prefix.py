class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs)==0:
            return ""
        
        base=strs[0]
        result=""

        for i in range(0,len(base)):
            for word in strs[1:]:
                if len(word)==i or word[i]!=base[i]:
                    return result
        
            result+=base[i]

        return result