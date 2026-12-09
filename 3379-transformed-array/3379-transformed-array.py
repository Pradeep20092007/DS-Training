class Solution:
    def constructTransformedArray(self, nums):
        n = len(nums)
        result = []
        for i in range(n):

            if nums[i] > 0:
                index = (i + nums[i]) % n
                result.append(nums[index])

            elif nums[i] < 0:
                index = (i + nums[i]) % n
                result.append(nums[index])

            else:
                result.append(0)

        return result