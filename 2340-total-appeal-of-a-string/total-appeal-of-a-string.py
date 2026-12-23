class Solution:
    def appealSum(self, s):
        total = 0
        last_seen = {}
        n = len(s)
        for i in range(n):
            ch = s[i]
            prev_index = last_seen.get(ch, -1)
            left_choices = i - prev_index
            right_choices = n - i
            total += left_choices * right_choices
            last_seen[ch] = i  
        return total