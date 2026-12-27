class Solution:
    # wait this is a recursion problem ??
    def letterCombinations_my_solution(self, digits: str) -> list[str]:
        val = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        results = [""]
        prev_len = 0
        for digit in digits:
            result_len = len(results)
            for i in range(prev_len, result_len):
                for char in val.get(digit):
                    results.append(results[i] + char)
            prev_len = result_len

        return results[result_len::]

    # That recursive solution
    def letterCombinations(self, digits: str) -> list[str]:
        val = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        result = []

        def dfs(remaining, text=""):
            if len(text) == len(digits):
                result.append(text)
                return

            for char in val.get(remaining[0]):
                dfs(remaining[1:], text + char)

        dfs(digits)
        return result


print((Solution()).letterCombinations("2"))
print((Solution()).letterCombinations("23"))
print((Solution()).letterCombinations("234"))
