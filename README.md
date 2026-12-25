# DSA-Programs

## Valid Parentheses

The [Valid Parentheses solution](valid_parentheses.py) checks whether a string containing `()`, `[]`, and `{}` is valid.

### Program

```python
class Solution:
    def isValid(self, s):
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in pairs:
                if not stack or stack.pop() != pairs[char]:
                    return False
            else:
                stack.append(char)

        return len(stack) == 0
```

### Example

The program checks `"()"`, `"()[]{}"`, `"(]"`, `"([)]"`, and `"{[]}"`.

Run it with:

```bash
python valid_parentheses.py
```

Output:

```text
(): True
()[]{}: True
(]: False
([)]: False
{[]}: True
```

### How It Works

1. Create an empty stack and a dictionary that maps each closing bracket to its matching opening bracket.
2. Loop through each character in `s`.
3. If the character is an opening bracket, add it to the stack.
4. If the character is a closing bracket, check that the stack is not empty and remove the top bracket.
5. Compare the removed opening bracket with the matching bracket for the closing bracket.
6. Return `False` immediately if the stack is empty or the brackets do not match.
7. After the loop, return `True` only if the stack is empty.

The stack ensures that brackets close in the correct reverse order. The algorithm uses `O(n)` time and `O(n)` extra space in the worst case, where `n` is the length of the string.

## Two Sum

The [Two Sum solution](two_sum.py) finds two indices in a list whose values add up to a target value.

### Program

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

        return []
```

### Example

The program uses:

```python
nums = [2, 7, 11, 15]
target = 9
```

Run it with:

```bash
python two_sum.py
```

Output:

```text
nums: [2, 7, 11, 15]
target: 9
indices: [0, 1]
```

### How It Works

1. Create an empty dictionary named `seen`.
2. Loop through `nums` while keeping the current index and number.
3. Calculate the complement: `target - num`.
4. Check whether the complement was already stored in `seen`.
5. If it was, return the previous complement index and the current index.
6. Otherwise, store the current number with its index.
7. If no pair is found, return an empty list.

The dictionary provides an average lookup time of `O(1)`, so the complete algorithm uses `O(n)` time and `O(n)` extra space.

## Longest Substring Without Repeating Characters

The [Longest Substring Without Repeating Characters solution](longest_substring_without_repeating_characters.py) finds the length of the longest substring that has no repeated characters.

### Program

```python
class Solution:
    def lengthOfLongestSubstring(self, s):
        last_seen = {}
        left = 0
        longest = 0

        for right, char in enumerate(s):
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1

            last_seen[char] = right
            longest = max(longest, right - left + 1)

        return longest
```

### Example

The program uses:

```python
s = "abcabcbb"
```

Run it with:

```bash
python longest_substring_without_repeating_characters.py
```

Output:

```text
s: abcabcbb
longest substring length: 3
```

The longest substrings are `"abc"`, `"bca"`, and `"cab"`; all have length `3`.

### How It Works

1. Start with `left = 0` and `longest = 0`.
2. Use `right` to move through every character in the string.
3. Store each character's latest index in `last_seen`.
4. If a character appeared at or after `left`, move `left` past its previous position.
5. Update `last_seen[char]` with the current index.
6. Calculate the current substring length as `right - left + 1`.
7. Update `longest` when the current substring is longer.
8. Return `longest` after the loop.

The sliding window checks each character once, so the time complexity is `O(n)`. The dictionary uses `O(k)` extra space, where `k` is the number of characters stored.

## Longest Palindromic Substring

The [Longest Palindromic Substring solution](longest_palindromic_substring.py) finds the longest substring of a string that reads the same forward and backward.

### Program

```python
class Solution(object):
    def longestPalindrome(self, s):
        best_start = best_end = 0

        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for center in range(len(s)):
            for left, right in (expand(center, center), expand(center, center + 1)):
                if right - left > best_end - best_start:
                    best_start, best_end = left, right

        return s[best_start:best_end + 1]
```

### Example

The program uses:

```python
s = "babad"
```

Run it with:

```bash
python longest_palindromic_substring.py
```

Output:

```text
s: babad
longest palindromic substring: bab
```

Both `"bab"` and `"aba"` are valid answers for this input. The example returns `"bab"`.

### How It Works

1. Start with `best_start = 0` and `best_end = 0`, initially representing the first character.
2. For each character in `s`, treat that character as the center of a possible palindrome.
3. Call `expand` once for an odd-length palindrome, such as `"aba"`.
4. Call `expand` again for an even-length palindrome, such as `"abba"`.
5. The `expand` function moves outward while the characters on both sides match.
6. When expansion stops, the function converts the expanded boundaries back to the palindrome's valid start and end positions.
7. Compare the newly found palindrome length with the best palindrome length found so far.
8. Update `best_start` and `best_end` when the new palindrome is longer.
9. Return the substring between `best_start` and `best_end`, inclusive.

The algorithm expands around every center in the string. It uses `O(n^2)` time for the worst case and `O(1)` extra space, excluding the result string.

## Palindrome Number

The [Palindrome Number solution](palindrome_number.py) checks whether an integer reads the same forward and backward.

### Program

```python
class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x = x // 10

        return original == reverse
```

### Example

The program checks `121`, `-121`, and `10`.

Run it with:

```bash
python palindrome_number.py
```

Output:

```text
121: True
-121: False
10: False
```

### How It Works

1. If `x` is negative, return `False` because negative numbers are not palindromes.
2. Save the original number in `original`.
3. Initialize `reverse` to `0`.
4. Use `x % 10` to find the last digit of `x`.
5. Add that digit to `reverse` by using `reverse = reverse * 10 + digit`.
6. Remove the last digit from `x` with integer division: `x = x // 10`.
7. Repeat until `x` becomes `0`.
8. Return `True` if `original` is equal to `reverse`; otherwise, return `False`.

For example, `121` becomes `reverse = 121`, so it is a palindrome. `10` becomes `reverse = 1`, so it is not a palindrome.

The loop runs for the number of digits in `x`. The time complexity is `O(d)`, and the extra space complexity is `O(1)`, where `d` is the number of digits.

## Roman to Integer

The [Roman to Integer solution](roman_to_integer.py) converts a Roman numeral string into an integer.

### Program

```python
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
```

### Example

The program converts `"III"`, `"LVIII"`, and `"MCMXCIV"`.

Run it with:

```bash
python roman_to_integer.py
```

Output:

```text
III: 3
LVIII: 58
MCMXCIV: 1994
```

### How It Works

1. Create a dictionary that stores the integer value of each Roman numeral symbol.
2. Add the value of every symbol in the input string to `total`.
3. Define the six subtractive pairs: `"IV"`, `"IX"`, `"XL"`, `"XC"`, `"CD"`, and `"CM"`.
4. For each pair, count how many times it appears in the string.
5. Subtract twice the value of the pair's first symbol. This changes the initial addition of both symbols into subtraction for the first symbol.
6. For example, `"IV"` initially adds `1 + 5 = 6`. Subtracting `2 * 1 = 2` gives `4`.
7. Return the final `total`.

The algorithm first sums all symbols and then adjusts for subtractive pairs. It uses `O(n)` time, where `n` is the length of the string, and `O(1)` extra space.

## Longest Common Prefix

The [Longest Common Prefix solution](longest_common_prefix.py) finds the longest string prefix shared by every string in a list.

### Program

```python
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
```

### Example

The program checks `["flower", "flow", "flight"]`, `["dog", "racecar", "car"]`, `["interview", "internet", "internal"]`, and an empty list.

Run it with:

```bash
python longest_common_prefix.py
```

Output:

```text
['flower', 'flow', 'flight']: fl
['dog', 'racecar', 'car']:
['interview', 'internet', 'internal']: inter
[]:
```

### How It Works

1. If `strs` is empty, return `""` because there are no strings to compare.
2. Set `prefix` equal to the first string. This is the initial prefix candidate.
3. Compare `prefix` with each remaining word using `word.startswith(prefix)`.
4. If the word does not start with `prefix`, remove the last character from `prefix`.
5. Repeat until the remaining words begin with `prefix`, or until `prefix` becomes empty.
6. If `prefix` becomes empty, no common prefix exists, so return `""`.
7. After every word has been checked, return `prefix`.

In the first example, the initial prefix is `"flower"`. It is shortened to `"flow"` and then `"fl"`, which is common to all three strings.

For `n` strings with maximum string length `m`, the algorithm uses `O(n * m)` time in the worst case and `O(1)` extra space.

## Remove Duplicates from Sorted Array

The [Remove Duplicates from Sorted Array solution](remove_duplicates_from_sorted_array.py) removes duplicate values in-place from a sorted array.

### Program

```python
class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k
```

### Example

The program checks `[1, 1, 2]` and `[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]`.

Run it with:

```bash
python remove_duplicates_from_sorted_array.py
```

Output:

```text
[1, 2]: k = 2
[0, 1, 2, 3, 4]: k = 5
```

The array is modified in-place. The returned value `k` is the number of unique elements. The first `k` elements contain the unique values in sorted order.

### How It Works

1. If `nums` is empty, return `0`.
2. Start with `k = 1` because the first element is already in the result position.
3. Loop through the array starting from index `1`.
4. Compare the current value `nums[i]` with the last unique value `nums[k - 1]`.
5. If the values are different, copy `nums[i]` into `nums[k]`.
6. Increase `k` because a new unique value was found.
7. Continue through the array and return `k`.

This is a two-pointer approach. It uses `O(n)` time, where `n` is the array length, and `O(1)` extra space.

## Merge Two Sorted Lists

The [Merge Two Sorted Lists solution](merge_two_sorted_lists.py) combines two sorted linked lists into one sorted linked list.

### Program

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = tail = ListNode(0)

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        tail.next = list1 if list1 else list2
        return dummy.next
```

### Example

The program merges:

```text
list1: [1, 2, 4]
list2: [1, 3, 4]
```

Run it with:

```bash
python merge_two_sorted_lists.py
```

Output:

```text
list1: [1, 2, 4]
list2: [1, 3, 4]
merged: [1, 1, 2, 3, 4, 4]
```

### How It Works

1. Create a dummy node and use `tail` to point to the end of the merged list.
2. Continue while both input lists have nodes.
3. Compare the value at `list1` with the value at `list2`.
4. Attach the smaller node to `tail.next`.
5. Move the pointer of the list from which the node was taken to the next node.
6. Move `tail` to the node that was just attached.
7. If one list becomes empty, attach the remaining nodes of the other list directly.
8. Return `dummy.next`, which skips the dummy node and points to the merged list.

The comparison loop visits each node once. The time complexity is `O(n + m)`, where `n` and `m` are the lengths of the two lists. The extra space complexity is `O(1)` because the existing nodes are reused.

## Remove Element

The [Remove Element solution](remove_element.py) removes every occurrence of a value from a list in-place.

### Program

```python
class Solution:
    def removeElement(self, nums, val):
        k = 0

        for x in nums:
            if x != val:
                nums[k] = x
                k += 1

        return k
```

### Example

The program uses:

```text
nums = [3, 2, 2, 3], val = 3
nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2
```

Run it with:

```bash
python remove_element.py
```

Output:

```text
nums: [2, 2], k = 2
nums: [0, 1, 3, 0, 4], k = 5
```

The list is modified in-place. The returned value `k` is the number of elements that are not equal to `val`. The first `k` elements contain those remaining values.

### How It Works

1. Initialize `k` to `0`. It represents the next position in which to store a retained element.
2. Loop through every element `x` in `nums`.
3. If `x` is not equal to `val`, copy `x` into `nums[k]`.
4. Increase `k` because one retained element was stored.
5. If `x` is equal to `val`, skip it and continue to the next element.
6. Return `k` after all elements have been checked.

This is a two-pointer or in-place overwrite approach. It uses `O(n)` time, where `n` is the length of `nums`, and `O(1)` extra space.

## Find the Index of the First Occurrence in a String

The [Find the Index of the First Occurrence solution](find_index_of_first_occurrence.py) uses the KMP algorithm to find the first position of `needle` inside `haystack`.

### Program

```python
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
```

### Example

The program checks `("sadbutsad", "sad")`, `("leetcode", "leeto")`, `("hello", "")`, and `("aaaaa", "bba")`.

Run it with:

```bash
python find_index_of_first_occurrence.py
```

Output:

```text
haystack: "sadbutsad", needle: "sad" -> 0
haystack: "leetcode", needle: "leeto" -> -1
haystack: "hello", needle: "" -> 0
haystack: "aaaaa", needle: "bba" -> -1
```

### How It Works

1. If `needle` is empty, return `0`.
2. Build the longest prefix suffix (LPS) array for `needle`. `lps[i]` stores the length of the longest proper prefix of `needle[:i + 1]` that is also a suffix.
3. Initialize `i` for `haystack` and `j` for `needle` to `0`.
4. Compare characters in `haystack` and `needle`.
5. If characters match, move both pointers forward.
6. When `j` reaches the length of `needle`, a complete match was found. Return `i - j`, the match's starting index.
7. If characters do not match and `j` is not `0`, move `j` backward using `lps[j - 1]` to skip characters already known to match.
8. If `j` is `0`, move forward through `haystack`.
9. If the loop finishes without a match, return `-1`.

The LPS preprocessing uses `O(m)` time and the string search uses `O(n)` time, where `n` is the length of `haystack` and `m` is the length of `needle`. The algorithm uses `O(m)` extra space.