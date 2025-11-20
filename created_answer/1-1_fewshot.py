import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(300000)

def solve():
  # Use fast I/O
  input = sys.stdin.read
  data = input().split()

  iterator = iter(data)
  n = int(next(iterator))
  a = int(next(iterator))
  b = int(next(iterator))

  # Read tree edges
  adj = [[] for _ in range(n + 1)]
  degrees = [0] * (n + 1)

  for _ in range(n - 1):
    u = int(next(iterator))
    v = int(next(iterator))
    adj[u].append(v)
    adj[v].append(u)
    degrees[u] += 1
    degrees[v] += 1

  # CASE 1: Tree edges are more expensive or equal (minimize tree edges)
  if a >= b:
    # Check if Star Graph (one node connected to all others)
    is_star = False
    for i in range(1, n + 1):
      if degrees[i] == n - 1:
        is_star = True
        break

    if is_star:
      # Must use 1 tree edge to enter/leave the center
      print(a + (n - 2) * b)
    else:
      # Can use 0 tree edges
      print((n - 1) * b)

  # CASE 2: Tree edges are cheaper (maximize tree edges)
  else:
    # DP state:
    # dp[u][0]: Max edges in subtree u, u not necessarily available for parent
    # dp[u][1]: Max edges in subtree u, u available to connect to parent

    dp = [[0, 0] for _ in range(n + 1)]

    def dfs(u, p):
      sum_dp0 = 0
      deltas = []

      for v in adj[u]:
        if v == p:
          continue
        dfs(v, u)
        sum_dp0 += dp[v][0]
        # Gain of connecting u-v
        gain = 1 + dp[v][1] - dp[v][0]
        deltas.append(gain)

      # Sort deltas descending to pick best children to connect
      deltas.sort(reverse=True)

      # Calculate dp[u][0]: u can connect to up to 2 children
      take_0 = 0
      take_1 = deltas[0] if len(deltas) > 0 and deltas[0] > 0 else 0
      take_2 = deltas[1] if len(deltas) > 1 and deltas[1] > 0 else 0

      dp[u][0] = sum_dp0 + max(0, take_1 + take_2)

      # Calculate dp[u][1]: u can connect to at most 1 child
      dp[u][1] = sum_dp0 + take_1

    # Run DP from root 1
    dfs(1, -1)

    max_tree_edges = dp[1][0]
    # Cost = (tree_edges * a) + (non_tree_edges * b)
    ans = max_tree_edges * a + (n - 1 - max_tree_edges) * b
    print(ans)

if __name__ == '__main__':
  solve()
