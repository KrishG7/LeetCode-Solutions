class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        m=len(potions)
        ans=[]
        low=0

        for s in spells:
            min_potion=(success+s-1)//s
            low, high = 0, m
            while low<high:
                mid=(low+high)//2
                if potions[mid]>=min_potion:
                    high=mid
                else:
                    low=mid+1
            ans.append(m-low)
        return ans
