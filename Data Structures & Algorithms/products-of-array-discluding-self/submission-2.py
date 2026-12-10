import math


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
    
        prefix = [1]
        postfix = [1]*len(nums)
        result = []
        for i in range(1,len(nums)):
            prefix.append(prefix[i-1]*nums[i-1])

        for j in range(-1,-len(prefix),-1):
            postfix[j-1] = nums[j]*postfix[j]

        for k in range(len(nums)):
          result.append(prefix[k]*postfix[k])

        return result
