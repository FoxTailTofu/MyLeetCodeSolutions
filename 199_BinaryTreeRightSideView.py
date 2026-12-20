class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # DFS solution
    def rightSideView_my_solution(self, root: TreeNode | None) -> list[int]:
        result = []

        def visit(node, height=0):
            if not node:
                return
            # we always visit right first, so any node at new height is confirmed to be right-most node
            # only exception is root, but root is also right-most cause there's only one option at height 0
            if len(result) == height:
                result.append(node.val)
            # visit right first
            visit(node.right, height + 1)
            visit(node.left, height + 1)

        visit(root)
        return result

    # so everyone is doing bfs I guess
    # appearently my solution is not how everyone done it but I don't care
    def rightSideView_bfs(self, root: TreeNode | None) -> list[int]:
        # the funny case
        if root is None:
            return []
        
        result = []

        def bfs(nodes, height=0):
            next_layer = []
            for n in nodes:
                if n.left:
                    next_layer.append(n.left)
                if n.right:
                    next_layer.append(n.right)
            if len(next_layer) > 0:
                bfs(next_layer, height + 1)

            # n is always the last node in nodes(right-most)
            result.append(n.val)

        bfs([root], 0)
        # the result is in reverse.
        result.reverse()
        return result


# too lazy, done by LLM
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


print(Solution().rightSideView_bfs(build_tree([1, 2, 3, 4, None, None, None, 5])))
print(Solution().rightSideView_bfs(build_tree([1, None, 3])))
