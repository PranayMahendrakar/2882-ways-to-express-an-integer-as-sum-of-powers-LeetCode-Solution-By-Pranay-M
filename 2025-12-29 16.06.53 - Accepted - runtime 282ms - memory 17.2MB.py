class Solution:
    def numberOfWays(self, n: int, x: int) -> int:
        MOD = 10**9 + 7
        
        # Generate all x-th powers up to n
        powers = []
        i = 1
        while i ** x <= n:
            powers.append(i ** x)
            i += 1
        
        # DP: count ways to form sum using subset of powers
        # dp[j] = number of ways to form sum j
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for p in powers:
            # Process in reverse to avoid using same power twice
            for j in range(n, p - 1, -1):
                dp[j] = (dp[j] + dp[j - p]) % MOD
        
        return dp[n]