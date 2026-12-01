class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)
        def count(x):
            return (x // a + x // b + x // c) - (x // ab + x // bc + x // ac) + (x // abc)
        return bisect_left(range(2 * 10**9 + 1), n, key=count)