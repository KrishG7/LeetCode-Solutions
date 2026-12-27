class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        out=[False]*len(candies)
        can_max=max(candies)
        for i in range(len(candies)):
            if candies[i]+extraCandies>=can_max:
                out[i]=True
        return out
