graph = { 
  'A': ['B' , 'C'], 
  'B' :['D','E'], 
  'C' :['F' , 'G'], 
  'D' :[] , 
  'E' :[], 
  'F' :[], 
  'G' :[]  
} 
 
print(graph) 
#initializations 
visited_node ={} 
level={} 
parent={} 
bfs_traversal =[] 
queue = [] 
for node in graph.keys() : 
  visited_node[node] = False 
  parent[node]=False 
  level[node]= -1 
 

s= "A" #start node 
visited_node[s]=True 
level[s] = 0 
queue.append(s) 
while queue: 
  u = queue.pop(0) 
  bfs_traversal.append(u) 
  for v in graph[u]: 
    if not visited_node[v]: 
      visited_node[v]=True 
      parent[v]=u 
      level[v]=level[u]+1 
      queue.append(v) 
 
print('Traversal path :' , bfs_traversal) 
#print distance of node from source node  
print('Levels are : ' ,level) 
print('level of node E is : ' , level['E']) 
print('level of node A is : ' , level['A']) 
#to print shortest distance from node to source node 
 
x= input('Enter a node to calculate its shortest distance : ') 
x=x.capitalize() 
x = f'{x}' 
path = [] 
 
while x is not False: 
  path.append(x) 
  y = parent[x] 
  x = y 
path.reverse() 
print('Path is : ' , path) 