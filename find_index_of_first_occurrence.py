class Solution(object):
    def strStr(self, haystack, needle):
        if not needle:
            return 0

        lps = [0] * len(needle)
        length = 0
        i = 1

        while i < len(needle):
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length:
                length = lps[length - 1]
            else:
                i += 1

        i = j = 0
        while i < len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                if j == len(needle):
                    return i - j
            elif j:
                j = lps[j - 1]
            else:
                i += 1

        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("sadbutsad", "sad"),
        ("leetcode", "leeto"),
        ("hello", ""),
        ("aaaaa", "bba"),
    ]

    for haystack, needle in test_cases:
        result = solution.strStr(haystack, needle)
        print(f'haystack: "{haystack}", needle: "{needle}" -> {result}')
