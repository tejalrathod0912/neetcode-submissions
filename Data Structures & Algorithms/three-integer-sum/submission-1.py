class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result: List[List[int]]=[]
        nums.sort() #[-4,-1,-1,0,-1,2]

        for i in range(len(nums)-2):
            
            left: int = i+1
            right: int = len(nums) -1

            if i > 0 and left < right and nums[i] == nums[i-1]:
                continue
            
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if left < right and total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left = left + 1

                    while left < right and nums[left] == nums[left-1]:
                        left = left +1
                    
                elif left < right and total < 0:
                    left = left + 1

                    while left < right and nums[left] == nums[left-1]:
                        left = left +1

                else:
                    right = right - 1
                    while left < right and nums[right] == nums[right+1]:
                        right = right -1 
        return result



                

        