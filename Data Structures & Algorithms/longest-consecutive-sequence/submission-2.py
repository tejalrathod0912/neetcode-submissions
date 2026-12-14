class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        counter = 0
        max_counter = 0
        #[2,3,4,4,5,10,20] 
        i = 0
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            if i == 0:
                counter = 1
            
            elif nums[i] == nums[i-1]+1:
                counter = counter +1
            else:
                max_counter = max(counter,max_counter)
                counter = 1
        return max(counter,max_counter)
            
            
