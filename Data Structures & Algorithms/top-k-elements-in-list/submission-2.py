# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         count = {}
#         for i in nums:
#             count[i] = count.get(i,0) + 1
#         return sorted(count ,key = count.get, reverse = True)[:k]
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        result = []
        n = len(nums)
        for i in nums:
            count[i] = count.get(i,0) + 1
        buckets = [[]for i in range(n+1)]

        for num, count in count.items():
            buckets[count].append(num)
        for c in range(n ,0 , -1):
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result
       





