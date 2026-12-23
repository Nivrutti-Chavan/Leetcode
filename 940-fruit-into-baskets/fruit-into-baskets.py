
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        low = 0
        high = 0
        result = 0
        hash = {}

        while high < len(fruits):

            # Add current fruit into dictionary
            hash[fruits[high]] = hash.get(fruits[high], 0) + 1

            # Check whether window has at most 2 types
            if len(hash) <= 2:
                size = high - low + 1
                result = max(result, size)

            # Shrink window if more than 2 types
            while len(hash) > 2:
                hash[fruits[low]] -= 1

                if hash[fruits[low]] == 0:
                    del hash[fruits[low]]

                low += 1

            # Move high pointer
            high += 1

        return result
