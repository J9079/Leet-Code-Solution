class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        i=0
        k=1
        j=len(prices)
        maxProfit=0
        while k<j:
          if prices[i]<prices[k]:
            profit=prices[k]-prices[i]
            maxProfit=max(profit,maxProfit)
          else:
            i=k
          k+=1  
        return maxProfit        