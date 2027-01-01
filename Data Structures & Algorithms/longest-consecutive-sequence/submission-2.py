class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sort = sorted(nums)
        counter = 1
        maximum = 1
        i = 0

        while i < len(sort) - 1:
            if sort[i+1] - sort[i] == 1:
                counter += 1
                maximum = max(counter, maximum)

            elif sort[i+1] == sort[i]:
                pass

            else:
                counter = 1

            i += 1

        return maximum