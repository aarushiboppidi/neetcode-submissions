class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        #[1,2,2,4,5,6]

        new = set(nums)
        left = 0
        long = 0
        add = 0
        
        for num in new:
            while num - add in new:
                add += 1
                long = max(long, add)
            else:
                add = 1
        return long
            
