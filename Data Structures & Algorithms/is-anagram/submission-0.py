class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # seen = set()
        # for i in range(len(s)):
        #     count_s = 1
        #     count_k = 0
        #     for j in range(i+1, len(s)):
        #         if s[i] == s[j]:
        #             count_s += 1

        #     for k in range(len(t)):
        #         if s[i] == t[k]:
        #             count_k += 1
            
        #     if count_s != count_k and s[i] not in seen:
        #         return False
        #     seen.add(s[i])
        # return True

        if len(s) != len(t):
            return False

        s = "".join(sorted(s))
        t = "".join(sorted(t))
        for i in range(len(s)):  
            if s[i] != t[i]:
                return False
        return True