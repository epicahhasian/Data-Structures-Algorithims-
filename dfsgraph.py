class Graph:
    def __init__ (self,total):
        self.total = total 
        self.adjacent = [[] for i in range (total)]

    def connect(self,x,y):
        self.adjacent[x-1].append (y-1)
        self.adjacent[y-1].append (x-1)

    def DFS_Util(self,source,visited,result):
        result.append(source)
        visited[source] = True 
        for i in self.adjacent[source]:
            if visited[i] == False:
                self.DFS_Util(i,visited,result)

    def dfs(self,source):
        visited = [False]*self.total 
        result = []
        self.DFS_Util(source,visited,result)
        return result 


ask = int(input("How many nodes would you like?"))
g = Graph(ask)
ask2 = int(input("Enter the number of connections between the nodes:"))
for i in range(ask2):
    x,y = map(int,list(input().split()))
    g.connect(x,y)
result1 = g.dfs(0)
print(result1)
