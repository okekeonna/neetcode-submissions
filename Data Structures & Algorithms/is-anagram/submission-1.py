class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        counts = {}
        
        for char in s:
            counts[char] = counts.get(char, 0) + 1
        for c in t:
            counts[c] = counts.get(c, 0) - 1

        return all(freq == 0 for freq in counts.values())

        