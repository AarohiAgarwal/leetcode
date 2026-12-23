class Solution(object):
    def twoSum(self, nums, target):
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         current_sum = nums[i] + nums[j]

        #         if current_sum == target:
        #             return [i, j]

        # return "target not matched"

        # with the help of dictionary
        n=len(nums)
        dict1={}
        for i in range(n):
            rem=target-nums[i]
            if rem in dict1:
                return [dict1[rem],i]
            dict1[nums[i]]=i