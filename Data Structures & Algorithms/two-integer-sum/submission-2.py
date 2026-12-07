class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i in range(len(nums)):
            dic[nums[i]] = i

        for i, num in enumerate(nums):
            remainder = target - num
            if remainder in dic and i != dic[remainder]:
                return [i, dic[remainder]]

        