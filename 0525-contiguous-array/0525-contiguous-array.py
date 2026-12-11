class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        for i in range(len(nums)):
          if nums[i]==0:
            nums[i]=-1
        sum=0
        longest=0
        maps = {0:-1}
        for i in range(len(nums)):
          sum +=nums[i]
          if sum in maps:
            longest=max(longest , i - maps[sum])
          if sum not in maps:
            maps[sum]=i    
        return longest      