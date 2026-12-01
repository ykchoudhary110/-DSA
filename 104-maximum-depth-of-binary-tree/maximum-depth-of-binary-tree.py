# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:#says it the root is none then it doesn't add any count further means leaf node or stoping conditon for hte reccursion
            return 0

        left_deapth = self.maxDepth(root.left)#its recusion calling maxDepth again and again untill it ended by if condtion 
        right_deapth = self.maxDepth(root.right)#same goes here live above recusion 
        return 1+max(left_deapth , right_deapth)# at the end the max level is know then jsut return it adn add 1 to it
    

        