class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        for i in range(n):
            while nums[i]!=nums[nums[i]-1]:
                j=nums[i]-1
                nums[i],nums[j]=nums[j],nums[i]
        for i in range(n):
            if nums[i]!=i+1:
                nums.append(i+1)
        return nums[n:]
