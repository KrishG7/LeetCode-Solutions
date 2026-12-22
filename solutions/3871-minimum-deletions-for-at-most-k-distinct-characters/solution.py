from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts=sorted(Counter(s).values())
        to_remove=len(counts)-k
        if to_remove<=0:
            return 0
        return sum(counts[:to_remove])

