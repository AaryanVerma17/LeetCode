class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        team = list(range(n))
        ans = []
        for u, v in requests:
            if team[u] == team[v]:
                ans.append(True)
                continue
            can_connect = True
            for x, y in restrictions:
                if (team[x] == team[u] and team[y] == team[v]) or (team[x] == team[v] and team[y] == team[u]):
                    can_connect = False
                    break
            ans.append(can_connect)
            if can_connect:
                old_team = team[v]
                new_team = team[u]
                for i in range(n):
                    if team[i] == old_team:
                        team[i] = new_team
        return ans