class Graph:
    def __init__ (self,total):
        self.total = total 
        self.adjacent = [[]*total for i in range (total)]

    def connect(self,x,y):
        self.adjacent [x-1].append(y-1)
        self.adjacent[y-1].append(x-1)

    def bfs(self,source):
        visited = [False]*self.total
        result = []
        queue = []
        queue.append(source)
        visited [source] = True 
        while len(queue) >0:
            s = queue.pop(0)
            result.append(s)
            for i in self.adjacent[s]:
                if visited[i] == False:
                    queue.append(i)
                    visited [i] = True 
        return result 

number = Graph(5)
number.connect(1,2) 
number.connect(2,3)
number.connect (2,4)
number.connect (4,5)
print(number.bfs(0))