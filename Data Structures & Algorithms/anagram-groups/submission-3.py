# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
#         groups = {}

#         for s in strs:
#             key = "".join(sorted(s))

#             if key not in groups:
#                 groups[key] = []

#             groups[key].append(s)

#         return list(groups.values())


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for s in strs:
            count = [0]*26
            for c in s  :
                count[ord(c)-ord("a")] +=1 
            key = tuple(count) 
            if key not in group:
                group[key]= []
            group[key].append(s)

        return list(group.values())

         
