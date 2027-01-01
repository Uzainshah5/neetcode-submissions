class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        has_seen= {}
        for num in nums:
            if num in has_seen:
                return True
            has_seen[num]=num

        return False



        