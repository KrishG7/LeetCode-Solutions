class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        out=[False]*(len(candies))
        max_can=max(candies)
        for i in range(len(candies)):
            if candies[i]+extraCandies>=max_can:
                out[i]=True
        return out
