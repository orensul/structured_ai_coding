

def wer(ref, hyp):
    ref_words = ref.split()
    hyp_words = hyp.split()

    dp = [[0] * (len(ref_words)+1) for _ in range(len(hyp_words)+1)]

    for j in range(len(ref_words)+1):
        dp[0][j] = j
    for i in range(len(hyp_words)+1):
        dp[i][0] = i

    for i in range(len(hyp_words)+1):
        for j in range(len(ref_words)+1):
            if hyp_words[i-1] == ref_words[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    return dp[-1][-1] / len(ref_words)

if __name__ == "__main__":
    ref = "the cat sat on the mat"
    hyp = "the cat is on mat"
    print(wer(ref, hyp))

