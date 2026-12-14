from collections import defaultdict
class pipe:
    #basic implemenation of a graph, but it will always be directed
    def __init__(self):
        self.adj = defaultdict(dict)

    def add(self, u, v, weight = 1):
        self.adj[u][v] = weight

        if v not in self.adj:
            self.adj[v] = {}
            
    # delete method here
    def remove_edge(self,u, v):
        if u in self.adj:
            self.adj[u].pop(v, None)
    
    def get_neighbors(self, n):
        return self.adj.get(n, {})
    