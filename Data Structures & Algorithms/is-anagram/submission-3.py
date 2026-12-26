class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # two strings s and t, rtn true if the two strings contain same length, and same count of each letter. ie , s = nabil t = liban, returns true.
        # use hash map, use letter as value and count as key 

        # compare the length and compare the count

        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for char in s:
            if char in countS:
                countS[char] += 1
            else:
                countS[char] = 1

        for char in t:
            if char in countT:
                countT[char] += 1
            else:
                countT[char] = 1

        return countS == countT