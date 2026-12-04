
def lcs(x, y):
    m, n = len(x), len(y)

    A = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if x[i - 1] == y[j - 1]:
                A[i][j] = A[i - 1][j - 1] + 1
            else:
                A[i][j] = max(A[i - 1][j], A[i][j - 1])

   
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            result.append(x[i - 1])   # character is part of the LCS
            i -= 1
            j -= 1
        elif A[i - 1][j] >= A[i][j - 1]:
            i -= 1                    # move up
        else:
            j -= 1                    # move left

    return A[m][n], "".join(reversed(result))


def is_subsequence(sub, s):
    it = iter(s)
    return all(ch in it for ch in sub)


if __name__ == "__main__":
    s1 = ("TAGTGTATTAATCGGAGACGAATTTAAGACACAAGTTTTCAAAATCAAGCGAGCT"
          "CATTACAACAATTAATCCTGATAATTTACGTGAACAATGTCCTAAAGAAAATTTATGAAA")
    s2 = "GTGGTTGTGTCGCGACAGGCCAGCATATTATCCTGAGGCGCTACCCCAAC"

    tests = [
        ("ABCBDAB", "BDCABA"),        
        ("ACCGGTCGAGTGCGCGGAAGCCGGCCGAA",
         "GTCGTTCGGAATGCCGTTGCTCTGTAAA"),  # CLRS DNA example
        ("ABC", "ABC"),               # identical strings
        ("ABC", "DEF"),               # nothing in common
        ("", "ABC"),                  # empty string
        ("AGGTAB", "GXTXAYB"),
        (s1, s2),                     # assigned DNA sequences
    ]

    for x, y in tests:
        length, sub = lcs(x, y)
        assert len(sub) == length
        assert is_subsequence(sub, x) and is_subsequence(sub, y)
        print(f"x   = {x!r}")
        print(f"y   = {y!r}")
        print(f"LCS = {sub!r}  (length {length})")
        print()