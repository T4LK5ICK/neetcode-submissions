class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        match_key = {}
        for str in strs:
            key = "".join(sorted(str))
            if key not in match_key:
                match_key[key]=[]
            match_key[key].append(str)
        return list((match_key.values()))
