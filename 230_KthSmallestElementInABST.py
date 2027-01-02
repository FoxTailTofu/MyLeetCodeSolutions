# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Just traverse inorder and return the Kth node?
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.index = 0
        self.target = None

        def inorder(node):
            if not node:
                return
            
            inorder(node.left)

            self.index+=1
            if self.index == k:
                self.target = node.val

            inorder(node.right)

        inorder(root)

        return self.target

# Below code done by AI, I'm too lazy to write testcase myself

def build_tree(values: list[int | None]) -> TreeNode | None:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1

    for node in queue:
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1

        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1

    return root


def test(values: list[int | None], k: int, expected: int) -> None:
    result = Solution().kthSmallest(build_tree(values), k)
    print("Correct" if result == expected else f"!!Wrong: got {result}, expected {expected}")


test([3, 1, 4, None, 2], 1, 1)
test([5, 3, 6, 2, 4, None, None, 1], 3, 3)
