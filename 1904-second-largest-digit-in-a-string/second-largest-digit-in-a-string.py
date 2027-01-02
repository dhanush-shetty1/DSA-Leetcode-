class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        for ch in s:
            if ch.isdigit():
                ans.append(int(ch))

        unique_digits = sorted(set(ans))
        
        if len(unique_digits) <= 1:
            return -1
        return unique_digits[-2]