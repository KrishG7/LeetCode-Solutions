class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum((i + 1) * s for i, s in enumerate(sorted(score)))

        # prereq[v] = bitmask of nodes that must be placed before v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        # dp maps: visited_mask -> max profit achievable so far
        dp = {0: 0}

        for pos in range(1, n + 1):
            next_dp = {}
            for mask, cur in dp.items():
                for v in range(n):
                    bit = 1 << v
                    if not (mask & bit) and (mask & prereq[v]) == prereq[v]:
                        nxt = mask | bit
                        val = cur + pos * score[v]
                        if val > next_dp.get(nxt, -1):
                            next_dp[nxt] = val
            dp = next_dp

        return dp[(1 << n) - 1]
        # prereq=[0]*n
        # for u,v in edges:
        #     prereq[v]|=(1<<u)
        
        # full_mask=1<<n
        # dp=[-1]*full_mask
        # dp[0]=0

        # for mask in range(full_mask):
        #     cur=dp[mask]
        #     if cur==-1:
        #         continue

        #     pos=mask.bit_count()+1
        #     for v in range(n):
        #         if not (mask & (1<<v)) and (mask & prereq[v])==prereq[v]:
        #             nxt=mask | (1<<v)
        #             val=cur+pos*score[v]
        #             if val>dp[nxt]:
        #                 dp[nxt]=val
        # return dp[full_mask-1]
