class Solution(object):
    def isValidBST(self, root):
       
        stack = []
        prev = float('-inf')
        node = root

        while stack or node:
        
            while node:
                stack.append(node)
                node = node.left

            node = stack.pop()
            
            if node.val <= prev:
                return False
            prev = node.val

            node = node.right

        return True
