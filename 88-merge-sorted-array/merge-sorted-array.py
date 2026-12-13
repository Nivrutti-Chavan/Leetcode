class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        non_zero = []
        for i in range(m):
            non_zero.append(nums1[i])
        non_zero = non_zero + nums2
        non_zero.sort()
        nums1[:] = non_zero

