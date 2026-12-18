# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
        ans=[]
        if root is None:
            return []
        q=[root]
  
        while q:
            for i  in range(len(q)):
                cnode=q.pop(0)
                if cnode.left:
                    q.append(cnode.left)
                if cnode.right:
                    q.append(cnode.right)
            ans.append(cnode.val)
                
        return ans