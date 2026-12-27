class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        wordCount = {}
        for char in p:
            wordCount[char] = wordCount.get(char, 0) + 1

        window = ""
        result = []
        for index in range(len(s)):
            char = s[index]
            wordCount[char] = wordCount.get(char, 0) - 1
            window = window + char

            if len(window) > len(p):
                wordCount[window[0]] = wordCount.get(window[0], 0) + 1
                window = window[1:]

            # not sure if there's better way to check all of them is 0
            match = True
            for key in wordCount:
                if wordCount.get(key) != 0:
                    match = False
                    break
            if match:
                result.append(index - len(p) + 1)

        return result


print(Solution().findAnagrams("cbaebabacd", "abc"))
print(Solution().findAnagrams("abab", "ab"))
