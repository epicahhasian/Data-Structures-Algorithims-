class Numbers():
    def __init__(self,elements):
        self.elements = elements 
        self.leftnode = None 
        self.rightnode = None 
def inorder(root):
    if root.leftnode is not None: 
        inorder(root.leftnode)
    print (root.elements)
    if root.rightnode is not  None:
        inorder(root.rightnode)

def insertvalue(root,input):
    if root == None:
        return Numbers(input)
    if input > root.elements:
        root.rightnode = insertvalue(root.rightnode,input)

    if input < root.elements:
        root.leftnode = insertvalue(root.leftnode,input)
    return root 

def search(root,input):
    if input == root.elements:
        return root 
    elif input > root.elements and root.rightnode is not None:
        return search(root.rightnode,input)
    elif input < root.elements and root.leftnode is not None:
        return search(root.leftnode,input)
    else:
        return -1 


def inordersuccesor(root):
    current = root 
    while current.leftnode is not None:
        current = current.leftnode
    return current 

def delete(root,input):
    if root == None:
        return root 
    if input > root.elements:
        root.rightnode = delete(root.rightnode,input)
    elif input< root.elements:
        root.leftnode = delete(root.leftnode,input)
    else:
        if root.leftnode is None: 
            temp = root.rightnode
            root = None
            return temp 
        elif root.rightnode is None:
            temp = root.leftnode
            root = None 
            return temp 
        else:
            temp = inordersuccesor(root)
            t = root.elements
            root.elements = temp.elements 
            temp.elements = t 
            root.rightnode = delete (root.rightnode,temp.elements)
        return root 

elementask = int(input("How many elements do you want in the tree?"))
root = None 
for i in range (elementask): 
    elements = int(input("Enter the node value:"))
    root = insertvalue(root,elements)
inorder(root)

searchnumber = int(input("What number would you like to search?"))
searched = search(root,searchnumber)
if searched == -1:
    print ("Element does not exist in tree")
else:
    print("Element is present in the tree")

deletenumber = int(input("Enter the node value you would like to delete:"))
root = delete(root,deletenumber)
inorder(root)





