from collections import deque
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        queue = deque(nums[0])
        visited = set(nums[0])

        while queue:
            current = queue.popleft()
            if current == target:
                return nums.index(current)
            neighbor = nums[0]
            for neighbors in neighbor:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor))

        return -1