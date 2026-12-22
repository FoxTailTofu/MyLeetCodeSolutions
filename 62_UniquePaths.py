class Solution:
    # This is just a math problem no? where is my dp
    def uniquePaths_my_solution(self, m: int, n: int) -> int:
        def factorial(x):
            if x <= 1:
                return 1
            return x * factorial(x - 1)

        return factorial(m - 1 + n - 1) // factorial(m - 1) // factorial(n - 1)

    # reference: neetcode
    def uniquePaths_dp(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        dp[m - 1][n - 1] = 1
        start = True
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if start:
                    start = False
                    continue
                right = dp[i + 1][j] if i + 1 < m else 0
                bottom = dp[i][j + 1] if j + 1 < n else 0
                dp[i][j] = right + bottom
        return dp[0][0]


print(Solution().uniquePaths_dp(3, 7))
print(Solution().uniquePaths_dp(3, 2))
