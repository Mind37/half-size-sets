"""Compare the displayed proof with the generated rows and check connectivity."""
from test_cubic import new,build,combinations
from pathlib import Path
from collections import defaultdict
data=(Path(__file__).resolve().parents[2]/'half-size-sets.md').read_text()
data=data.split(r'\label{tab:gadget}')[1].split(r'\end{tabular}')[0]
table=[line.split('&') for line in data.splitlines() if line.split('&')[0].strip().isdigit()]
assert len(table)==12
names='p q r a_0 a_1 a_2 a_3 a_4 a_5 a_6 a_7 b_1 b_2 b_3 b_4 b_5 b_6 b_7'.split()
for i,(cols,row) in enumerate(zip(table,new),1):
    assert int(cols[0])==i
    assert tuple(names.index(x.strip().strip('$')) for x in cols[1:5])==row
for col,want in [(5,{0,1,2,12}),(6,{2,13})]:
    odd=set()
    for cols,row in zip(table,new):
        if r'\bullet' in cols[col]:odd.symmetric_difference_update(row)
    assert odd==want
assert len({tuple(sorted(p)) for e in new for p in combinations(e,2)})==72
print('Displayed rows agree with generator. 72 distinct pairs.')
def connected(E,n):
    adj=defaultdict(set)
    for e in E:
        for v in e:adj[v].update(e)
    seen=set()
    stack=[0]
    while stack:
        i=stack.pop()
        if i not in seen:
            seen.add(i)
            stack.extend(adj[i]-seen)
    return seen==set(range(n))
assert connected(new,18)
for seed in range(20):
    E,pin,pos,n=build([(1,1,1),(-2,3,4),(-5,-6,7)],seed)
    assert connected(E,n)
print('Local copy and 20 complete cores with disjoint source clauses connected.')
