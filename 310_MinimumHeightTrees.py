from collections import deque, defaultdict


class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        # return self.findMinHeightTrees_timedout(n,edges)
        # return self.findMinHeightTrees_neetcode_trim_edge(n, edges)
        return self.findMinHeightTrees_two_pass(n, edges)

    def findMinHeightTrees_neetcode_trim_edge(
        self, n: int, edges: list[list[int]]
    ) -> list[int]:
        if n == 1:
            return [0]

        # node_map = node => [next_nodes]
        node_map = defaultdict(list)
        for a, b in edges:
            node_map[a].append(b)
            node_map[b].append(a)

        # edge_count = node => edge_count
        # leave => nodes with edge_count == 1
        edge_count = {}
        leave = deque()
        for i in range(n):
            length = len(node_map[i])
            edge_count[i] = length
            if length == 1:
                leave.append(i)

        while leave:
            # only less than 2 nodes remaining => they're the answer
            if n <= 2:
                return list(leave)

            # len(leave) actually takes a snapshot of current length, so it won't change during for loop
            for i in range(len(leave)):
                leaf = leave.popleft()
                n -= 1
                for nei in node_map[leaf]:
                    edge_count[nei] -= 1
                    if edge_count[nei] == 1:
                        leave.append(nei)
        return []

    # find the longest chain LH, the minimum height will be nodes_count_in_chain // 2
    # root will be the center of LH, so at max there's only 2 answers?

    # if there's two different longest chain, then there's can be more answer
    # => I find one with two different longest chain, but they'll share the center, so still 2 answers max
    #    But I'll need to figure out why that's the case

    # but like, how do I find the longest chain?
    # I can start from each node, extend it and remember (root + the minimum height) then return all the answer with minimum height

    # Idea: start from the leaf node(only one edges), cut them down one by one and return the last one/two answer
    # What's the last one: all of the remaining set is leaf node

    # I think this solution works, just seek itself takes too long to compute
    def findMinHeightTrees_timedout(self, n: int, edges: list[list[int]]) -> list[int]:
        self.best = n

        node_map = {}
        for i in range(n):
            node_map[i] = []

        for a, b in edges:
            node_map[a].append(b)
            node_map[b].append(a)

        def seek(node, visited: list[int] = []):
            current = 0
            for next_node in node_map[node]:
                if next_node not in visited:
                    visited.append(node)
                    current = max(current, seek(next_node) + 1)
                    visited.pop()
            return current

        answers = []
        best = n
        for i in range(n):
            length = seek(i)
            if length < best:
                answers = []
                answers.append(i)
                best = length
            elif length == best:
                answers.append(i)
        return answers

    # adjusted from timedout version I wrote, basically the idea of no matter where I start
    # the fartherest node will be gurantee to be one of the leaf node in the longest chain
    # then start from that node we can find the visit list of longest chain end to end
    # after I just return the center two
    def findMinHeightTrees_two_pass(self, n: int, edges: list[list[int]]) -> list[int]:
        if n == 1:
            return [0]

        node_map = {}
        for i in range(n):
            node_map[i] = []

        for a, b in edges:
            node_map[a].append(b)
            node_map[b].append(a)

        self.deepest = 0
        self.last_node = 0
        self.visit_list = []

        def seek(node, visited: list[int] = [], depth=0):
            if depth > self.deepest:
                self.deepest = depth
                self.last_node = node
                self.visit_list = visited.copy()
                self.visit_list.append(node)

            for next_node in node_map[node]:
                if next_node not in visited:
                    visited.append(node)
                    seek(next_node, visited, depth + 1)
                    visited.pop()

        # start from anywhere, we can find the gurantee fartherest node
        seek(0)

        # reset data, try again from last_node
        self.deepest = 0
        self.visit_list = []

        # start from one end of chain, we can remember the entire visit chain
        seek(self.last_node)

        # return center of visit_list
        length = len(self.visit_list)
        if length % 2 == 1:
            return [self.visit_list[length // 2]]
        else:
            return [self.visit_list[length // 2], self.visit_list[length // 2 - 1]]



# print(Solution().findMinHeightTrees(4, [[1, 0], [1, 2], [1, 3]]))
# print(Solution().findMinHeightTrees(1, []))
# print(Solution().findMinHeightTrees(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]))
print(Solution().findMinHeightTrees(3, [[0, 1], [0, 2]]))
