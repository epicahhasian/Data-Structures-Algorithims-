class Numbers():
    def __init__(self,elements):
        self.elements = elements 
        self.leftnode = None 
        self.rightnode = None 




def delete(root,input):
    if root is  None:
        return None
    if input > root.elements:
        root.rightnode = delete(root.rightnode,input)
    elif input< root.elements:
        root.leftnode = delete(root.leftnode,input)
    else:
        if root.leftnode is None and root.rightnode is None:
            return None 
    return root 

root = Numbers(5)
root.leftnode = Numbers(3) 
root.rightnode = Numbers(4) 
root = delete(root,3)
print(root.elements)
print(root.leftnode)
print(root.rightnode.elements)
