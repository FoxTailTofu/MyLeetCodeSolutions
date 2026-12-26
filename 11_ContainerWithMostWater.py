class Solution:
    # time limit exceed
    def maxArea_bruteforce(self, height: list[int]) -> int:
        best = 0
        for left in range(len(height) - 1):
            for right in range(left + 1, len(height)):
                best = max(best, min(height[left], height[right]) * (right - left))
        return best

    # To be honest, I don't know why this can work
    # But idealy it just move the pointer with lower height closer to center because there's no benefit moving the higher one
    def maxArea(self, height: list[int]) -> int:
        best = 0
        left, right = 0, len(height) - 1

        while left < right:
            water = min(height[left], height[right]) * (right - left)
            best = max(best, water)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best


print((Solution()).maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
print((Solution()).maxArea([1, 1]))
