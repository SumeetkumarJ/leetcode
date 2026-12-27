class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index = {val: i for i, val in enumerate(inorder)}
        pre = 0

        def build(left, right):
            nonlocal pre

            if left > right:
                return None

            val = preorder[pre]
            pre += 1
            root = TreeNode(val)
            mid = index[val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)