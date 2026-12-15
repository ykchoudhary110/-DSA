# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:


    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        right_deapth =self.maxDepth(root.right)
        left_deapth = self.maxDepth(root.left)
        return 1+max(right_deapth, left_deapth)
    
        
        # return at the end it keeps on returning answer to the funciton thsu it is changing the value in left_deapth whenever it is called
        # calling fuction calls returns everytime  



    #     if root is None:#says it the root is none then it doesn't add any count further means leaf node or stoping conditon for hte reccursion
    #         return 0

    #     left_deapth = self.maxDepth(root.left)#its recusion calling maxDepth again and again untill it ended by if condtion 
    #     right_deapth = self.maxDepth(root.right)# plus remeber right_deapth doesn't means that i will going is only in right side as it calls maxDepth evertime which will find the max deatph so this will work everytime and same goes here left above recusion 
    #     return 1+max(left_deapth , right_deapth)# at the end the max level is know then jsut return it adn add 1 to it
    # #if doubt jsut ask the ai it will help you to understand it adn remember to use root.right not right.node or right.root , root comes first followed by "."adn the the side which you have to visit

        