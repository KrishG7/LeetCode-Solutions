class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        if n < 3:
            return 1
        
        a, b, c = 0, 1, 1
        for _ in range(3, n + 1):
            a, b, c = b, c, a + b + c
        return c
        # if n<2:
        #     return n
        # tr=[0]*(n+1)
        # tr[1]=1
        # tr[2]=1
        # for i in range(3,n+1):
        #     tr[i]=tr[i-1]+tr[i-2]+tr[i-3]
        # return tr[n]
