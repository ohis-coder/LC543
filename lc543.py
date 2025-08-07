def diameterOfBinaryTree(self, root):
    self.max_diameter = 0
    self._get_height_and_diameter(root)
    
    return self.max_diameter

def _get_height_and_diameter(self, node):
    if node is None:
        return 0
    
    left = self._get_height_and_diameter(node.left)
    right = self._get_height_and_diameter(node.right)
    self.max_diameter = max(self.max_diameter, left + right)
    return 1 + max(left, right)
