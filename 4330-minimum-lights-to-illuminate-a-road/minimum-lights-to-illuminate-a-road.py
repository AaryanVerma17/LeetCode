class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                diff[left] += 1
                diff[right + 1] -= 1
        is_lit = [False] * n
        active = 0
        for i in range(n):
            active += diff[i]
            is_lit[i] = active > 0
        position = 0
        bulb_added = 0
        while position < n:
            if is_lit[position]:
                position += 1
            else:
                bulb_added += 1
                position += 3
        return bulb_added