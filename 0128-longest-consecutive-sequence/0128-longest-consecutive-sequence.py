class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        max_length=0
        num=set(nums)
        for i in num:
          if i-1 not in num:
            count=1
            while i+count in num:
              count+=1
            max_length= max(max_length,count)     
        return max_length        