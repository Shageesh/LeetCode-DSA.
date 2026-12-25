class Solution:
    def finalPrices(self, prices):
        stack=[]
        n=len(prices)
        for i in range(n):

            while stack and prices[stack[-1]]>=prices[i]:
                ind=stack.pop()
                prices[ind]=prices[ind]-prices[i]

            stack.append(i)
        return prices