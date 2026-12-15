# Count each letter in s, then subtract for each letter in t. Any letter missing or going below zero means not an anagram.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letter_count = dict()
        for letter in s:
            letter_count[letter] = letter_count.get(letter, 0) + 1
        for letter in t:
            if letter_count.get(letter, 0) == 0:
                return False
            else:
                letter_count[letter] = letter_count.get(letter, 0) - 1 
        return True
        