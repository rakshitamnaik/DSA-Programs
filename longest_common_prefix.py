class Solution:
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""

        prefix = strs[0]

        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]

                if not prefix:
                    return ""

        return prefix


if __name__ == "__main__":
    solution = Solution()
    examples = [
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
        ["interview", "internet", "internal"],
        [],
    ]

    for strs in examples:
        result = solution.longestCommonPrefix(strs)
        print(f"{strs}: {result}")
