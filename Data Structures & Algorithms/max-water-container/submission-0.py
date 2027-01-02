# class Solution:
#     def maxArea(self, heights: List[int]) -> int:
#         max_area = -1
#         for i in range(len(heights)):
#             j=i+1
#             while j < len(heights) :
#                 height = min(heights[i],heights[j])
#                 width = j-i
#                 area = height * width
#                 if(area > max_area):
#                     max_area = area
#                 j+=1    
#         return max_area            
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = -1
        left = 0
        right = len(heights)-1
        while(left < right):
            
            height = min(heights[left],heights[right])
            width = right - left
            area = height * width 

            if(area > max_area):
                max_area = area

            if(min(heights[left],heights[right])==heights[left]):
                left+=1
            else:
                right-=1 
        


        return max_area          

   


            

    
        

    
        