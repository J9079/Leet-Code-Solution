class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        res={}
        for i in range(len(nums)):
          current_num=nums[i]
          is_in=target-current_num
          if is_in in res:
            return [res[is_in],i]
          res[current_num] = i
        return []          