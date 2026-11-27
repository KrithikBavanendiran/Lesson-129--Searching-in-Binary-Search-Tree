class Node:
    def __init__(self, key):
        self.val=key
        self.left=None
        self.right=None

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key==root.val:
            return root
        elif key>root.val:
            root.right=insert(root.right, key)
        else:
            root.left=insert(root.left, key)
        
        return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)
    
if __name__=="__main__":
    root=None
    root=insert(root, 50)
    root=insert(root, 30)
    root=insert(root, 20)
    root=insert(root, 40)
    root=insert(root, 70)
    root=insert(root, 60)
    root=insert(root, 80)
    inorder(root)