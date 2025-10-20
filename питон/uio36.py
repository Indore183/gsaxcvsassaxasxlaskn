import sys
sys.setrecursionlimit(2100)
def F(n):
  if n <= 42:
    return n
  else:
    return ((n+1)*(n-1)*F(n-1))
print((F(2042)+F(2043))/F(2041))
