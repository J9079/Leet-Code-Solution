class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum=0
        for i in range(k):
          sum+=nums[i]
        avarage=sum
        for i in range(k,len(nums)):
          sum+=nums[i]  
          sum -=nums[i-k]
          avarage=max(avarage,sum)
        return avarage/k        