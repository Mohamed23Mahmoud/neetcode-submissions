class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 1. Quick exit: different lengths can never be anagrams
        if len(s) != len(t):
            return False

        # 2. Create two Hash Maps to count character frequencies
        countS, countT = {}, {}

        # 3. Count each character in both strings at the same time
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1

        # 4. Compare the two Hash Maps
        return countS == countT