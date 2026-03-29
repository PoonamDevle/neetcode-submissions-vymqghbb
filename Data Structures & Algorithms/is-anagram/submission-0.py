class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1 = {}
        list2 = {}
        for i in range(len(s)):
            if s[i] not in list1:
                list1[s[i]] = 1
            else: list1[s[i]] += 1
        for j in range(len(t)):
            if t[j] not in list2:
                list2[t[j]] = 1
            else: list2[t[j]] += 1
        return list1 == list2