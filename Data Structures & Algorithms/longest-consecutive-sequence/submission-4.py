# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         if not nums:
#             return 0

#         counter = 1
#         maximum = 1
#         i = 0

#         while i < len(nums) - 1:
#             if nums[i+1] - nums[i] == 1 or nums[i] - nums[i+1] == 1:
#                 counter += 1
#                 maximum = max(counter, maximum)

#             elif nums[i+1] == nums[i] or nums[i] == nums[i+1] :
#                 pass

#             else:
#                 counter = 1

#             i += 1

#         return maximum

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mynums = set(nums)

        maximum = 0

        for num in mynums:
            if num - 1 not in mynums:
                counter = 1

                while num + counter in mynums:
                    counter += 1

                maximum = max(counter, maximum)

        return maximum