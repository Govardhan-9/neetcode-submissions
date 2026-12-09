class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sc_f = {}
        tc_f = {}
        
        for ch in s:
            if ch in sc_f:
                sc_f[ch] += 1
            else:
                sc_f[ch] = 1

        for ch in t:
            if ch in tc_f:
                tc_f[ch] += 1
            else:
                tc_f[ch] = 1

        return sc_f==tc_f
        