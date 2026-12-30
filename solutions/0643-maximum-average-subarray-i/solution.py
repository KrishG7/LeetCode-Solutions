class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        w_sum=sum(nums[:k])
        max_sum=w_sum
        for i in range(k,len(nums)):
            w_sum+=nums[i]-nums[i-k]
            if w_sum>max_sum:
                max_sum=w_sum
        return max_sum/k
