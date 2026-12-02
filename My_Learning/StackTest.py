
from parameter import tree

class Stack :
    def __init__(self):
        self.item = []

    def push(self):
        self.item.append()

    def IsEmpty(self):
        return len(self.item) == 0 
    
    def pop(self):
        if not self.IsEmpty():
            return self.item.pop()
        
    def peek(self):
        if not self.IsEmpty():
            return self.item[-1]
        
    def size(self):
        if not self.IsEmpty():
            return len(self.item)
        
    def display(self):
        print(self.item)


    def check_braket(self,text):

        stack = []

        par = {
            ')':'(',
            ']':'[',
            '}':'{'
        }

        for ch in text :

            if ch in "({[" :

                stack.append(ch)

            elif ch in ")}]" :

                if len(stack) == 0 :
                    return False
                

                top = stack.pop()

                if top != par[ch]:
                    return False
                
        return len(stack) == 0
    
    def Infix_to_postfix(self,exp):

        stack = Stack()

        output = ""

        priority = {
            '+':1,
            '-':1,
            '*':2,
            '/':2
        }

        for ch in exp :

            if ch.isalnum():
                output += ch 

            elif ch in "+-*/":

                while (not stack.IsEmpty() and priority[stack.peek()] >= priority[ch]):

                    output += stack.pop()

                stack.push(ch)

        while not stack.IsEmpty():
            output += stack.pop()

        return output 
    
    def dfs(self,tree,start):

        stack = [start]
        vis = []

        while stack :

            node = stack.pop()

            if node not in vis :

                print(node,end="")

                vis.append(node)

            for ch in reversed(tree[node]):

                stack.append(ch)

    





s = Stack()

s.dfs(tree,"B")








            
                    


        
        




    

    

        




    

