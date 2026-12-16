def typos(a, b):
    dp = list(range(len(b) + 1))

    for i, char_a in enumerate(a, 1):
        prev = dp[0]
        dp[0] = i
        for j, char_b in enumerate(b, 1):
            temp = dp[j]
            if char_a == char_b:
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j - 1])
            prev = temp

    return dp[-1]

