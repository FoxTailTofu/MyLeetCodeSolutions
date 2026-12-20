class Solution:
    # https://www.youtube.com/watch?v=REOH22Xwdkk
    def subsets_recursive(self,nums: list[int]) -> list[list[int]]:
        result = []
        subset = []

        # I have the same idea, but I don't think I can figure the code out lmao
        def dfs(index):
            if index >= len(nums):
                result.append(subset.copy())
                return

            subset.append(nums[index])
            dfs(index+1)
            subset.pop()
            dfs(index+1)

        dfs(0)
        return result

    def subsets_ai_copy_once(self, nums):
        result = [[]]

        for n in nums:
            for i in range(len(result)):
                result.append(result[i] + [n]) # what

        return result

    # So many array copy ahh ass code, also it's not recursive
    def subsets_my_solution(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        for n in nums:
            temp = []
            for r in result:
                newset = r.copy()
                newset.append(n)
                temp.append(r)
                temp.append(newset)
            result = temp.copy()
        return result

print(Solution().subsets_my_solution_copy_once([1,2,3]))