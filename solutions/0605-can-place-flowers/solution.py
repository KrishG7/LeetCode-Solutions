class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n==0:
            return True
        #Input guarantees no adjacent 11's in flowerbed so:
        i,length=0,len(flowerbed)
        while i<length:
            if flowerbed[i]==1:
                i+=2
            elif i==length-1 or flowerbed[i+1]==0:
                n-=1
                if n==0:
                    return True
                i+=2
            else:
                i+=3
        return False

