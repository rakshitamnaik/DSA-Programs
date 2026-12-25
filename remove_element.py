class Solution:
    def removeElement(self, nums, val):
        k = 0

        for x in nums:
            if x != val:
                nums[k] = x
                k += 1

        return k


if __name__ == "__main__":
    solution = Solution()
    examples = [
        ([3, 2, 2, 3], 3),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2),
    ]

    for nums, val in examples:
        k = solution.removeElement(nums, val)
        print(f"nums: {nums[:k]}, k = {k}")
