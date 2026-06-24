import networkx as nx

G = nx.DiGraph()

G.add_edge(
    'Current',
    'Hydrogen Production',
    relation='increases'
)

G.add_edge(
    'Current',
    'Health',
    relation='decreases'
)

G.add_edge(
    'Health',
    'Efficiency',
    relation='affects'
)

G.add_edge(
    'Efficiency',
    'Hydrogen Yield',
    relation='affects'
)

print()

print('='*50)
print('KNOWLEDGE GRAPH')
print('='*50)

for u,v,data in G.edges(data=True):

    print(
        f'{u} --{data["relation"]}--> {v}'
    )

print()
