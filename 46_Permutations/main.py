from collections import deque


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        all_permutaions = []
        partial_permutaions = deque([([], nums)])

        while partial_permutaions:
            permutation, rest_nums = partial_permutaions.popleft()

            if not rest_nums:
                all_permutaions.append(permutation)

            for index, num in enumerate(rest_nums):
                partial_permutaions.append(
                    (permutation + [num], rest_nums[:index] + rest_nums[index + 1 :])
                )

        return all_permutaions
