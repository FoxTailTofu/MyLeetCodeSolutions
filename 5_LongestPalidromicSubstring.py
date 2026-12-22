class Solution:
    # I really don't like we using 2 find() for two cases
    def longestPalindrome(self, s: str) -> str:
        if len(s) < 2:
            return s

        def find(l, r):
            while 0 <= l and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return (l + 1, r - 1)

        best = 0
        result = ""
        for i in range(len(s) - 1):
            # odd case
            l1, r1 = find(i, i)
            if r1 - l1 + 1 > best:
                result = s[l1 : r1 + 1]
                best = r1 - l1 + 1
            # even case
            l2, r2 = find(i, i + 1)
            if r2 - l2 + 1 > best:
                result = s[l2 : r2 + 1]
                best = r2 - l2 + 1

        return result


def valid(i, o):
    ans = Solution().longestPalindrome(i)
    good = ans == o
    print("pass" if good else "bad: {} | {} | {}".format(i, ans, o))


valid("babad", "bab")
valid("abbc", "bb")
valid("abba", "abba")
valid("abcba", "abcba")
valid("", "")
valid("a", "a")
valid("abcde", "a")
