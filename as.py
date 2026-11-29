from cmath import inf


class BinaryTree:

    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None
        self.i = 0


    def __insertleft(self,value):
        if self.left is None:
            self.left = BinaryTree(value)
        else:
            self.left.insert(value)

    def __insertright(self,value):
        if self.right is None:
            self.right = BinaryTree(value)
        else:
            self.right.insert(value)

    def insert(self,value):
        if self.value > value:
            self.__insertleft(value)
        elif self.value < value:
            self.__insertright(value)
        else:
            return None

    def show(self):
        if self.left is not None:
            print(self.left.value)
            self.left.show()
        if self.right is not None:
            print(self.right.value)
            self.right.show()

    def __lookleft(self,value):
        if self.left is None:
            return False
        elif self.left.value == value:
            return True
        else:
            return self.left.find(value)

    def __lookright(self,value):
        if self.right is None:
            return False
        elif self.right.value == value:
            return True
        else:
            return self.right.find(value)

    def find(self,value):
        if self.value > value:
            return self.__lookleft(value)
        else:
            return self.__lookright(value)

    def height(self, i = 0):
        le = i
        ri = i
        if self.left is not None:
            le = self.left.height(i+1)
        if self.right is not None:
            ri = self.right.height(i+1)
        if le > ri:
            return le
        else:
            return ri

    def preorder(self):
        if self.value is not None:
            print(self.value)
        if self.left is not None:
            self.left.preorder()
        if self.right is not None:
            self.right.preorder()

    def inorder(self):
        if self.left is not None:
            self.left.inorder()
        if self.value is not None:
            print(self.value)
        if self.right is not None:
            self.right.inorder()

    def postorder(self):
        if self.left is not None:
            self.left.postorder()
        if self.right is not None:
            self.right.postorder()
        if self.value is not None:
            print(self.value)

    def mina(self,mins = 0):
        if self.left is not None:
            mins = self.left.value
            return self.left.mina(mins)
        else:
            return mins

    def maxi(self,mins = 0):
        if self.right is not None:
            mins = self.right.value
            return self.right.maxi(mins)
        else:
            return mins

    def bfs(self, tab= []):

        if self.value is not None:
            tab.append(self)
        while tab:
            if tab[0].left is not None:
                tab.append(tab[0].left)
            if tab[0].right is not None:
                tab.append(tab[0].right)
            print(tab[0].value)
            tab.pop(0)

    def is_bst(self,mini=float('-inf'),maxa=float('inf')):
        le = 0
        ri = 0
        if self is not None:
            if mini < self.value < maxa:
                if self.left is not None and self.value < maxa:
                    le = self.left.is_bst(mini,self.value)
                if self.right is not None and self.value > mini:
                    ri =  self.right.is_bst(self.value, maxa)
                if maxa > le > mini:
                    return True
                elif maxa > ri > mini:
                    return True


            else:
                return False
            return True


root = BinaryTree(10)


root.insert(8)
root.insert(12)
root.insert(6)
root.insert(15)
root.insert(6)
root.insert(7)
root.insert(5)
root.insert(4)

print(root.is_bst())













