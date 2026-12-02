from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(a,b):
            ra , rb = find(a) , find(b)
            if ra != rb:
                parent[rb] = ra
        for a , b in pairs:
            union(a,b)
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            indices.sort()
            for idx , ch in zip(indices,chars):
                res[idx] = ch
        return "".join(res)