# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        queue = deque([root,0])
        maxdepth = 0

        while queue:
            node, depth = queue.popleft()
            maxdepth = max(depth,max)
            if node.left is not None:
                queue.append(self.left, depth+1)
            if node.right is not None:
                queue.append(self.right, depth+1)
        return maxdepth
    
