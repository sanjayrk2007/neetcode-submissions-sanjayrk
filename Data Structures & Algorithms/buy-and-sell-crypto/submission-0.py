class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=0
        j=i+1
        mini=0
        while(j<len(prices)):
            if(prices[i]<prices[j]):
                curr=prices[j]-prices[i]
                mini=max(mini,curr)
            else:
                i=j
            j+=1
        return mini
            
          

