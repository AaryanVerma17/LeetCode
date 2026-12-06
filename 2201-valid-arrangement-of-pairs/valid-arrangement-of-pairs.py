class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj_map = {}
        exit_cnt = {}
        entry_cnt = {}
        for item in pairs:
            left = item[0]
            right = item[1]
            if left not in adj_map:
                adj_map[left] = []
            adj_map[left].append(right)
            exit_cnt[left] = exit_cnt.get(left, 0) + 1
            entry_cnt[right] = entry_cnt.get(right, 0) + 1
        origin = pairs[0][0]
        for key in exit_cnt:
            out_val = exit_cnt.get(key, 0)
            in_val = entry_cnt.get(key, 0)
            if out_val - in_val == 1:
                origin = key
                break
        trail = []
        pile = [origin]
        while len(pile) > 0:
            curr = pile[-1]
            if curr in adj_map and len(adj_map[curr]) > 0:
                nxt = adj_map[curr].pop()
                pile.append(nxt)
            else:
                trail.append(pile.pop())
        trail.reverse()
        ans = []
        for idx in range(len(trail) - 1):
            temp = [trail[idx], trail[idx + 1]]
            ans.append(temp)
        return ans