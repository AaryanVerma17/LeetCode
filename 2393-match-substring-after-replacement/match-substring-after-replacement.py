class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        map_set = {(m[0], m[1]) for m in mappings}
        for start in range(len(s) - len(sub) + 1):
            sub_list = list(sub)
            for p in range(len(sub_list)):
                if (sub_list[p], s[start + p]) in map_set:
                    sub_list[p] = s[start + p]
            if "".join(sub_list) == s[start : start + len(sub)]:
                return True        
        return False