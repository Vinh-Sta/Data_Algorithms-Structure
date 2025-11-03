class DisjointSet:
  def __init__(self, vertices):
    self.parent = {vertex: vertex for vertex in vertices}
    self.rank = {vertex: 0 for vertex in vertices}
  def find(self, vertex):
    if self.parent[vertex] != vertex:
      self.parent[vertex] = self.find(self.parent[vertex])
    return self.parent[vertex]
  def union(self, vertex1, vertex2):
    root1 = self.find(vertex1)
    root2 = self.find(vertex2)
    if root1 != root2:
      if self.rank[root1] > self.rank[root2]:
        self.parent[root2] = root1
      elif self.rank[root1] < self.rank[root2]:
        self.parent[root1] = root2
      else:
        self.parent[root2] = root1
        self.rank[root1] += 1





def kruskal(graph):
  edges = []
  for vertex, neighbors in graph.items():
    for neighbor, weight in neighbors:
      if (neighbor, vertex, weight) not in edges:
        edges.append((vertex, neighbor, weight))
  edges.sort(key=lambda edge:edge[2])
    
  vertices = list(graph.keys())
  disjoint_set = DisjointSet(vertices)

  mst = []
  for u,v, weight in edges:
    if disjoint_set.find(u) != disjoint_set.find(v):
      mst.append((u,v,weight))
      disjoint_set.union(u,v)
      if len(mst) == len(vertices) - 1:
        break
        
  return mst










if __name__ == "__main__":
  
  
  graph = {
    'A': [('F', 3), ('B', 2), ('D', 1)],
    'B':[('A', 2), ('C', 7), ('D', 2), ('F', 4)],
    'C':[('B', 7), ('D', 5)],
    'D':[('A', 1), ('B', 2), ('C', 5)],
    'F':[('A', 3), ('B', 4)]
  }
  mst = kruskal(graph)
  for u, v, weight in mst:
    print(f"Edge from {u} to {v} with weight {weight}")

   