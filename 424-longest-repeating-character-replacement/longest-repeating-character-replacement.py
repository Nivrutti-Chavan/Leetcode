class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        low = 0
        high = 0
        result = 0
        hash = {}
        max_freq = 0

        for high in range(len(s)):

            hash[s[high]] = hash.get(s[high], 0) + 1

            max_freq = max(max_freq, hash[s[high]])

            size = high - low + 1

            if size - max_freq > k:
                hash[s[low]] -= 1
                low += 1

            size = high - low + 1
            result = max(result, size)

        return result