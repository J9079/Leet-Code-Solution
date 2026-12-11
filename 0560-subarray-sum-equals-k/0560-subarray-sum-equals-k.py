class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        sum=0
        freq={0:1}
        for num in nums:
          sum+=num
          new = sum - k
          if new in freq:
            count+= freq[new]
          freq[sum] = freq.get(sum,0)+1    
        return count        