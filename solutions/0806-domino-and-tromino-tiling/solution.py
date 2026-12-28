class Solution:
    def numTilings(self, n: int) -> int:
        MOD=10**9+7
        if n<=2:
            return n
        
        f_prev2,f_prev1=1,2
        p_prev1=1

        for _ in range(3,n+1):
            f_curr=(f_prev1+f_prev2+ 2*p_prev1)%MOD
            p_curr=(p_prev1+f_prev2)%MOD

            f_prev2,f_prev1=f_prev1,f_curr
            p_prev1=p_curr
        
        return f_prev1
