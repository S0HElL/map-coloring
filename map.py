import networkx as nx
import matplotlib.pyplot as plt

# --- 1. Province Mapping and Graph Setup ---
# Province names for better output
province_names = {
    0: "Khorasan Shomali", 1: "Khorasan Razavi", 2: "Khorasan Jonoubi",
    3: "Sistan & Baluchestan", 4: "Golestan", 5: "Semnan", 6: "Yazd",
    7: "Kerman", 8: "Hormozgan", 9: "Mazandaran", 10: "Tehran",
    11: "Esfahan", 12: "Fars", 13: "Gilan", 14: "Qazvin", 
    15: "Alborz", 16: "Markazi", 17: "Qom", 18: "Chaharmahal & Bakhtiari",
    19: "Kohgiluyeh & Boyer-Ahmad", 20: "Bushehr", 21: "Ardebil", 
    22: "Zanjan", 23: "Kurdistan", 24: "Hamadan", 25: "Lorestan", 
    26: "Azarbaijan Sharghi", 27: "Azarbaijan Gharbi", 28: "Ilam", 
    29: "Kermanshah", 30: "Khuzestan" # Total 31 provinces (0-30)
}

V = 31 # Number of vertices
G = nx.Graph()
G.add_nodes_from(range(V))

# Edges (Adjacency List from the C++ code)
edges = [
    (0, 1), (0, 4), (0, 5), (1, 2), (1, 5), (1, 6), (2, 6), (2, 7), (2, 3), 
    (3, 7), (3, 8), (4, 5), (4, 9), (5, 9), (5, 10), (5, 17), (5, 11), (5, 6), 
    (6, 7), (6, 11), (6, 12), (7, 12), (7, 8), (8, 12), (9, 13), (9, 14), 
    (9, 15), (9, 10), (10, 15), (10, 16), (10, 17), (11, 16), (11, 17), 
    (11, 24), (11, 25), (11, 26), (11, 18), (11, 19), (11, 12), (12, 19), 
    (12, 20), (13, 21), (13, 22), (13, 14), (14, 22), (14, 23), (14, 15), 
    (14, 16), (15, 16), (16, 23), (16, 24), (16, 17), (18, 19), (18, 25), 
    (19, 25), (19, 20), (20, 25), (21, 22), (21, 26), (22, 26), (22, 27), 
    (22, 28), (22, 23), (23, 28), (23, 29), (24, 29), (24, 30), (25, 30), 
    (26, 27), (27, 28), (27, 28), (28, 29), (29, 30)
]
G.add_edges_from(edges)

# --- 2. Greedy Coloring Function (Ported from C++) ---
def greedy_coloring(graph, num_vertices):
    """Performs a greedy coloring on the graph, returns an array of colors."""
    # Initialize color array: result[u] is the color assigned to vertex u
    result = [-1] * num_vertices
    
    # Assign the first color (0) to the first vertex (0)
    result[0] = 0
    
    # A boolean array to keep track of available colors
    # available[cr] is True if color 'cr' is used by a neighbor, False otherwise
    available = [False] * num_vertices
    
    # Assign colors to the remaining V-1 vertices
    for u in range(1, num_vertices):
        # Mark all colors of neighbors as unavailable
        for v in graph.neighbors(u):
            if result[v] != -1:
                available[result[v]] = True
        
        # Find the smallest available color (cr)
        cr = 0
        while cr < num_vertices:
            if not available[cr]:
                break
            cr += 1
            
        # Assign the found smallest color
        result[u] = cr
        
        # Reset the available flags for the next iteration
        for v in graph.neighbors(u):
            if result[v] != -1:
                available[result[v]] = False
                
    return result

# --- 3. Run Coloring and Prepare Data ---
colors_assigned = greedy_coloring(G, V)
num_colors = max(colors_assigned) + 1
print(f"Total colors used: {num_colors}\n")

# Map integer colors to actual color names/codes for visualization
# Using a common palette for distinct colors
color_map_list = [
    'red', 'blue', 'green', 'yellow', 'purple', 'orange', 'cyan', 
    'magenta', 'lime', 'pink', 'brown', 'teal'
] * (num_colors // 12 + 1) # Repeat if more colors needed

node_colors = [color_map_list[colors_assigned[i]] for i in range(V)]

# Print the result (similar to C++ output)
print("Coloring of Iran map:")
for u in range(V):
    print(f"Vertex {u} ({province_names[u]}) ---> Color {colors_assigned[u]}")

# --- 4. Visualization using NetworkX and Matplotlib ---
plt.figure(figsize=(12, 12))
plt.title(f"Greedy Graph Coloring of Iran Provinces (Total Colors: {num_colors})")

# Define the layout for the nodes (spring_layout is a good general choice)
pos = nx.spring_layout(G, seed=42) 

# Draw the nodes with their assigned colors
nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=500)

# Draw the edges
nx.draw_networkx_edges(G, pos, alpha=0.5)

# Add node labels (province indices)
nx.draw_networkx_labels(G, pos, font_size=10, font_color='black')

# Create a legend for the colors
handles = []
labels = []
for i in range(num_colors):
    handles.append(plt.Line2D([0], [0], marker='o', color='w', label=f'Color {i}',
                             markerfacecolor=color_map_list[i], markersize=10))
    labels.append(f'Color {i}')

plt.legend(handles, labels, title="Assigned Colors", loc='lower right')

plt.axis('off') # Hide the axis
plt.show()