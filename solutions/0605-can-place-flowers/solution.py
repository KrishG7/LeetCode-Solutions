class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        check=n
        k=0

        while k<len(flowerbed):
            if flowerbed[k]==0 and (k==0 or flowerbed[k-1]==0) and (k+1==len(flowerbed) or flowerbed[k+1]==0):
                flowerbed[k]=1
                check-=1
            k+=1
        
        return check<=0
