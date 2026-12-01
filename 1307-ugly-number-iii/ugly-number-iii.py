
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        import math

        def lcm(x, y):
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc
                    + x // abc)

        low, high = 1, 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
