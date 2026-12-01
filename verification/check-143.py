from itertools import combinations
import csv
s = [1, 2, 4, 8, 15]
a = [0, 1, 3, 7, 5]
c = [2, 2, 2, 2, 3]
h = [[sum(c[k]*(-1)**((x & a[k]).bit_count()%2)
          for k in range(5) if x^y == s[k])
      for y in range(16)] for x in range(16)]
# h=5H, o=10O, g=75G. All checks use integer arithmetic.
o = [[5*(x//2 ^ y//2 == 1) + h[x//2][y//2]*(-1)**((x^y)&1)
      for y in range(32)] for x in range(32)]
g = [[80*(i==j) + 8*o[i][j] - 5 for j in range(32)] for i in range(32)]
def square(m, i, j):
    return sum(m[i][k]*m[k][j] for k in range(len(m)))
for i in range(16):
    for j in range(16):
        assert h[i][j] == h[j][i] and square(h,i,j) == 25*(i==j)
for i in range(32):
    assert o[i][i] == 0 and sum(o[i]) == 10
    assert g[i][i] == 75 and sum(g[i]) == 0
    for j in range(32):
        assert o[i][j] == o[j][i] and square(o,i,j) == 100*(i==j)
        assert g[i][j] == g[j][i] and square(g,i,j) == 160*g[i][j]
        assert (i==j) == (g[i][j]==75)
assert sum(g[i][i] for i in range(32)) == 15*160
for i,j,k in combinations(range(32),3):
    assert -5 in (g[i][j],g[j][k],g[k][i])
cycle = [0,2,6,14,30]
for i,j in zip(cycle, cycle[1:]+cycle[:1]):
    assert o[i][j] != 0 and g[i][j] != -5
with open('gram75.csv', newline='') as f:
    assert [[int(x) for x in row] for row in csv.reader(f)] == g
print('PASS: 1024 matrix identities per matrix, 4960 triples, rank 15, odd cycle', cycle)
