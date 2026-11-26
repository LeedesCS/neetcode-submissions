class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Check if lengths are different
        if len(s) != len(t):  # Use len() function, not s.len
            return False

        # Count letters in both strings
        letter_count_s = {}
        letter_count_t = {}

        for letter in s:
            if letter in letter_count_s:
                letter_count_s[letter] += 1
            else:
                letter_count_s[letter] = 1

        for letter in t:  # This loop was mistakenly nested inside the first loop
            if letter in letter_count_t:
                letter_count_t[letter] += 1
            else:
                letter_count_t[letter] = 1

        # Compare the dictionaries
        return letter_count_s == letter_count_t
