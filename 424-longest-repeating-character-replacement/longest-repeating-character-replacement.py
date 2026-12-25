from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = defaultdict(int)
        left = 0
        ans = 0
        max_freq = 0

        for right in range(len(s)):
            hashmap[s[right]] += 1

            max_freq = max(max_freq, hashmap[s[right]])

            while (right - left + 1) - max_freq > k:
                hashmap[s[left]] -= 1
                left += 1

            ans = max(ans, right - left + 1)

        return ans