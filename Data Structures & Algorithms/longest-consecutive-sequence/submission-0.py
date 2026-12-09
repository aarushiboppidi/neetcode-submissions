class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sort array
        # 2 pointers starting 
        # right one moves until 
        # length (r-l) updated
        # left = right
        # continue til end
        new = sorted(nums)
        left = 0 
        right = 1
        long = 0
        if len(new) == 1:
            return new[0]
        
        else:
            while right <= len(new) - 1 and left < right:
                if new[left] + x == new[right]:
                    right += 1
                    long = max(long, right - left)
                else:
                    left = right 
                    right += 1

        return long