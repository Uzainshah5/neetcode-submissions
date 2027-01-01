# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         cleaned = "".join(char.lower() for char in s if char.isalnum())
#         left = 0
#         right = len(cleaned)-1
#         while(left<right):
#             if(cleaned[right]==cleaned[left]):
#                 left+=1;
#                 right-=1;
#             else: 
#                 return False
#         return True
class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]
        