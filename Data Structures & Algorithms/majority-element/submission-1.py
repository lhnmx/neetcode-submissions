class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        curr_num = nums[0]
        curr_count = 0
        for num in nums:
            if num != curr_num:
                curr_num = num
                curr_count = 1
            else:
                curr_count += 1
            
            if curr_count > len(nums) / 2:
                return curr_num



        