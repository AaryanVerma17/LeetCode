class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        memo = {}
        def check(index1, index2, diff):
            if index1 == len(s1) and index2 == len(s2):
                return diff == 0
            state = (index1, index2, diff)
            if state in memo:
                return memo[state]
            if index1 < len(s1) and s1[index1].isdigit():
                number = 0
                for end in range(index1, len(s1)):
                    if not s1[end].isdigit():
                        break
                    number = number * 10 + int(s1[end])
                    if check(end + 1, index2, diff + number):
                        memo[state] = True
                        return True
                memo[state] = False
                return False
            if index2 < len(s2) and s2[index2].isdigit():
                number = 0
                for end in range(index2, len(s2)):
                    if not s2[end].isdigit():
                        break
                    number = number * 10 + int(s2[end])
                    if check(index1, end + 1, diff - number):
                        memo[state] = True
                        return True
                memo[state] = False
                return False
            if diff == 0:
                if index1 < len(s1) and index2 < len(s2) and s1[index1] == s2[index2]:
                    result = check(index1 + 1, index2 + 1, 0)
                else:
                    result = False
            elif diff > 0:
                if index2 < len(s2):
                    result = check(index1, index2 + 1, diff - 1)
                else:
                    result = False
            else:
                if index1 < len(s1):
                    result = check(index1 + 1, index2, diff + 1)
                else:
                    result = False
            memo[state] = result
            return result
        return check(0, 0, 0)