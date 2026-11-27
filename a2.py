class Node:
    def __init__(self, val):
        self.key=val
        self.left=None
        self.right=None

def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key==root.key:
            return root
        elif key>root.key:
            root.right=insert(root.right, key)
        else:
            root.left=insert(root.left, key)

        return root
        
def search(root, key):
    if root is None:
        return None
    if root.key==key:
        return root
    if key>root.key:
        return search(root.right, key)
    if key<root.key:
        return search(root.left, key)
    
if __name__=="__main__":
    root=None
    root=insert(root, 50)
    root=insert(root, 30)
    root=insert(root, 70)
    root=insert(root, 20)
    root=insert(root, 40)
    root=insert(root, 60)
    root=insert(root, 80)

    key=int(input("Enter the key to search: "))
    result=search(root, key)


    if result:
        print("Key found:", result.key)
    else:
        print("Key not found")
