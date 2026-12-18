class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:

        nums.sort()
        closest = float('inf')
        ans = 0

        for i in range(0, len(nums)-2):
            left = i+1
            right = len(nums)-1

            while left < right:
                sums = nums[i] + nums[left] + nums[right]
                diff = abs(target - sums)

                if sums == target:
                    return sums

                if diff < closest:
                    closest = diff
                    ans = sums

                elif sums < target:
                    left = left+1

                elif sums > target:
                    right = right-1

        return ans