class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_arr = sorted(list(s))
        t_arr = sorted(list(t))
        s = "".join(s_arr)
        t = "".join(t_arr)
        if s == t:
            return True
        return False