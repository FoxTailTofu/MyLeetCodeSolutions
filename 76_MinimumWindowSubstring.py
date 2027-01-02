from collections import defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # return self.minWindow_my_solution(s, t)
        return self.minWindow_optimize(s, t)

    def minWindow_my_solution(self, s: str, t: str) -> str:
        c_count = defaultdict(int)
        for char in t:
            c_count[char] += 1

        left = 0
        right = 0
        min_left, min_right, min_size = None, None, len(s) + 1

        while left <= right:
            # Check for match
            match = True
            for char in c_count:
                if c_count[char] > 0:
                    match = False
                    break

            # If match, check if it's the minWindow
            if match:
                size = right - left
                if size < min_size:
                    min_left = left
                    min_right = right
                    min_size = size

            # If not match and we hit end of stream, break
            if not match and right == len(s):
                break

            # We have more char to do, try to push the window base on if we match or not
            if match:
                char = s[left]
                if char in c_count:
                    c_count[char] += 1
                left += 1
            else:
                char = s[right]
                if char in c_count:
                    c_count[char] -= 1
                right += 1

        if min_left is None:
            return ""

        return s[min_left:min_right]

    def minWindow_optimize(self, s: str, t: str) -> str:
        c_count = defaultdict(int)
        for char in t:
            c_count[char] += 1

        missing = len(t)

        left, right = 0, 0
        best_left, best_size = None, len(s) + 1

        while right < len(s):

            char = s[right]
            if char in c_count:
                if c_count[char] > 0:
                    missing -= 1
                c_count[char] -= 1
                
            # While it's matching, push left until not match
            while missing == 0:
                size = right - left + 1
                if size < best_size:
                    best_left, best_size = left, size

                char = s[left]
                if char in c_count:
                    c_count[char] += 1
                    if c_count[char] > 0:
                        missing += 1
                left += 1

            # push right otherwise
            right += 1

        if best_size == len(s) + 1:
            return ""

        return s[best_left : best_left + best_size]


def test(a, b):
    print(Solution().minWindow(a, b))


test("ADOBECODEBANC", "ABC")  # BANC
test("A", "A")  # A
test("A", "AA")  # ""
test("cabwefgewcwaefgcf", "cae")  # cwae
