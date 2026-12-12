class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l = [abs(x) for x in nums]
        a = max(l)
        l.remove(a)
        b = max(l)
        c = 10 ** 5
        return a*b*c