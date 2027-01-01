# You are given an array of CPU tasks, each labeled with a letter from A to Z, and a number n.
# Each CPU interval can be idle or allow the completion of one task.

# Tasks can be completed in any order, but there's a constraint:
#   there has to be a gap of at least n intervals between two tasks with the same label.

# Return the minimum number of CPU intervals required to complete all tasks.

from collections import defaultdict, deque

# try to do this myself to have a better understanding of min-heap
# parent = (index - 1) // 2
# left = index * 2 + 1
# right = index * 2 + 2


class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, val):
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            raise IndexError("Nothing to pop")

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root

    def has_any(self):
        return len(self.heap) > 0

    def _swap(self, a, b):
        self.heap[a], self.heap[b] = self.heap[b], self.heap[a]

    # do this when push
    def _sift_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[parent] > self.heap[index]:
            self._swap(parent, index)
            self._sift_up(parent)

    # do this when pop
    def _sift_down(self, index):
        smallest = index
        left = index * 2 + 1
        right = index * 2 + 2
        # if inbound and left one is smaller
        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        # if inbound and right one is smaller
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right
        # if left or right is actually smaller than index, we sift down again from smallest
        if smallest != index:
            self._swap(index, smallest)
            self._sift_down(smallest)


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        # return self.leastInterval_my_solution(tasks, n)
        return self.leastInterval_heap(tasks, n)

    # Accepted but slow af
    def leastInterval_my_solution(self, tasks: list[str], n: int) -> int:
        self.task_count = defaultdict(int)
        self.task_sleep = defaultdict(int)
        self.timer = 0

        for task in tasks:
            self.task_count[task] += 1

        total = sum(self.task_count.values())

        # try to find the task I need to do first, if I can't find any just return None
        # basically the reason why this is slow
        def get_prior_task():
            prior_task = None
            largest = 0
            for task, count in self.task_count.items():
                if count > largest and self.task_sleep[task] < self.timer:
                    largest = count
                    prior_task = task

            if prior_task:
                self.task_sleep[prior_task] = self.timer + n
                self.task_count[prior_task] -= 1

            return prior_task

        while sum(self.task_count.values()) > 0:
            self.timer += 1
            # If I don't find any task I can schedule, just sleep
            if get_prior_task() is None:
                total += 1

        return total

    # the task name itself is not important, we just need to track count
    def leastInterval_heap(self, tasks: list[str], n: int) -> int:
        task_count = defaultdict(int)
        task_queue = MinHeap()

        for task in tasks:
            task_count[task] += 1
        for task in task_count:
            task_queue.push(-task_count[task])

        time = 0
        sleep_queue = deque()
        while task_queue.has_any() or sleep_queue:
            time += 1
            if task_queue.has_any():
                count = task_queue.pop() + 1
                if count != 0:
                    sleep_queue.append([count, time + n])

            if sleep_queue and time >= sleep_queue[0][1]:
                task_queue.push(sleep_queue.popleft()[0])

        return time


print(Solution().leastInterval(["A", "A", "A", "B", "B", "B"], 2))  # 8
print(Solution().leastInterval(["A", "C", "A", "B", "D", "B"], 1))  # 6
print(Solution().leastInterval(["A", "A", "A", "B", "B", "B"], 3))  # 10
print(Solution().leastInterval(["A", "B", "A", "C", "A"], 1))  # 5
