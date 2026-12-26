# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


#     4         preorder (4)[213][5]
#    / \        inorder  [123](4)[5]
#   2   5
#  / \          preorder (2)[1][3]
# 1   3         inorder [1](2)[3]


class Solution:
    # there's probably a way to do this without copying array, but it requires me to manage array boundary
    def buildTree_my_solution(
        self, preorder: list[int], inorder: list[int]
    ) -> TreeNode | None:
        if preorder == []:
            return None

        # TLDR: use preorder to find root, use inorder to find the length of left tree
        def build(preo: list[int], ino: list[int]):
            if preo == []:
                return None
            val = preo[0]
            index = ino.index(val)

            left = index - 0

            root = TreeNode(val)
            root.left = build(preo[1 : left + 1], ino[0:index])
            root.right = build(preo[1 + left :], ino[index + 1 :])

            return root

        return build(preorder, inorder)



def inorder(tree):
    if tree is None:
        return
    inorder(tree.left)
    print(tree.val, end=" ")
    inorder(tree.right)


# tree = Solution().buildTree([2, 1, 3], [1, 2, 3])
tree = Solution().buildTree([4, 2, 1, 3, 5], [1, 2, 3, 4, 5])
inorder(tree)
