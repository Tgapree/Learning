tree = {
        "A" : ["B","C"],
        "B" : ["D","E"],
        "C" : ["F","G"],
        "D" : [],
        "E" : [],
        "F" : [],
        "G" : []

    }

class Stack :
    def __init__(self):
        self.item = []

    def push(self,data):
        self.item.append(data)

    def isEmpty(self):
        return len(self.item) == 0
    
    def pop(self):

        if not self.isEmpty():
            return self.item.pop()
        
    def peek(self):

        if not self.isEmpty(): 
            return self.item[-1]
        
    def size(self):
        return len(self.item)
    
    def display(self):
        print(self.item)

    def check_braket(self,text):

        stack = []

        par = {
            ')':'('
            ,']':'['
            ,'}':'{'
        }

        for ch in text  :
            if ch in "({[":
                stack.append(ch)

            elif ch in ")}]":
                if len(stack) == 0 :
                    return False
                
                top = stack.pop()

                if top != par[ch]:
                    return False
                
        return len(stack) == 0
    
    def Infllix_To_Postflix(self,exp):
        stack = Stack()
        output = ""

        priority = {'+':1,
                    '-':1,
                    '*':2,
                    '/':2}
        
        for ch in exp :

            if ch.isalum():
                output += ch

            elif ch in "+-*/":
                while (not ch.isEmpty() and priority[stack.peek()] >= priority[ch]):

                    output += stack.pop()

                stack.push()


        while not stack.isEmpty():
            output += stack.pop()

        return
    

    def evo_postfix(exp):

        stack = []

        for ch in exp :
            if ch.isdigit():
                stack.append(int(ch))

            elif ch in "+-*/" :

                b = stack.pop()
                a = stack.pop()


                if ch == "+" :
                    stack.append(a+b)

                elif ch == "-" :
                    stack.append(a-b)

                elif ch == "*" :
                    stack.append(a*b)

                elif ch == "/" :
                    stack.append(a/b)

            return stack.pop()
        

    def A(self):

        print("A start")

        self.B()

        print("A END")

    def B(self) :

        print("B Start")


    def countdown(self,n):

        if n == 0 :
            return
        
        print(n)

        self.countdown(n-1)

    def factorial(self,n):

        if n == 1 :
            return 1 
        
        return n * self.factorial(n -1)
    
    def test(self,n):

        if n == 0 :
            return
        
        print(n)
        
        self.test(n-1)

        print(n)



    def dfs(self,tree,start):

        stack = [start]

        visit = []

        while stack :
            
            node = stack.pop()

            if node not in visit :

                print(node,end = "")

                visit.append(node)

                for ch in reversed(tree[node]) :

                    stack.append(ch)


    def next_g(self,arr):

        stack = []

        ans = []

        for num in arr :
            while stack and num > stack[-1]:

                ans[stack.pop()] = num

            stack.append(num)

        while stack :

            ans[stack.pop()] = -1

        return ans
    
    




    




s = Stack()
s.A()

s.countdown(3)
print(s.factorial(5))

s.test(3)
s.dfs(tree,"A")




                



            
    
    
    








