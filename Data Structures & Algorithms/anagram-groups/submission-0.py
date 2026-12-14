from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)
        for str_elem in strs:
            sorted_str = "".join(sorted(str_elem))
            anagrams_dict[sorted_str].append(str_elem)
        return list(anagrams_dict.values())