class Solution:
    def romanToInt(self, s):
        values = {
            "I": 1, "V": 5, "X": 10, "L": 50,
            "C": 100, "D": 500, "M": 1000
        }

        total = sum(values[symbol] for symbol in s)

        for pair in ("IV", "IX", "XL", "XC", "CD", "CM"):
            total -= 2 * values[pair[0]] * s.count(pair)

        return total


if __name__ == "__main__":
    solution = Solution()
    roman_numbers = ["III", "LVIII", "MCMXCIV"]

    for roman in roman_numbers:
        result = solution.romanToInt(roman)
        print(f"{roman}: {result}")
