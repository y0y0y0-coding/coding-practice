class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        num_to_count = {}
        for num in nums:
            num_to_count[num] = num_to_count.get(num, 0) + 1

        if len(num_to_count) < k:
            raise ValueError("nums has fewer than k distinct values")

        nums_sorted_by_count = sorted(num_to_count, key=num_to_count.get, reverse=True)

        return nums_sorted_by_count[:k]
