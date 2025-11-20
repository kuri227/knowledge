import sys

# 再帰の深さ制限を緩和（最大頂点数が多いため必須）
sys.setrecursionlimit(300000)


def solve():
  # 高速な入出力
  input = sys.stdin.read
  data = input().split()

  iterator = iter(data)
  try:
    n = int(next(iterator))
    a = int(next(iterator))
    b = int(next(iterator))
  except StopIteration:
    return

  # ノード数が少ない場合の例外処理（制約上は2以上だが念のため）
  if n <= 1:
    print(0)
    return

  # 隣接リストの構築
  adj = [[] for _ in range(n + 1)]
  degrees = [0] * (n + 1)

  for _ in range(n - 1):
    u = int(next(iterator))
    v = int(next(iterator))
    adj[u].append(v)
    adj[v].append(u)
    degrees[u] += 1
    degrees[v] += 1

  # --- ケース 1: a > b ---
  # コストの高い木の辺(a)を避けたい。
  # スターグラフかどうかだけ判定すればよい。
  if a > b:
    max_degree = 0
    for d in degrees:
      if d > max_degree:
        max_degree = d

    # スターグラフの場合（中心点が全ての点と繋がっている）
    # 補グラフで中心点が孤立するため、どうしても1本は木の辺が必要
    if max_degree == n - 1:
      print(a + (n - 2) * b)
    else:
      # それ以外は木の辺を使わずにハミルトンパスが作れる
      print((n - 1) * b)

  # --- ケース 2: a <= b ---
  # コストの安い木の辺(a)を優先的に使いたい。
  # 木DPを用いて、パスの一部として使える辺の最大数を求める。
  else:
    # dfs関数: (親と繋がれる最大辺数, 親と繋がない場合の最大辺数) を返す
    def dfs(u, p):
      base_sum = 0
      gains = []

      for v in adj[u]:
        if v == p:
          continue

        op, cl = dfs(v, u)
        base_sum += cl
        # 子vと繋ぐことによる「追加の」利得
        # (vが親と繋がる場合の辺数 + 今の辺1本) - (vが完結している場合の辺数)
        gains.append(op + 1 - cl)

      # 利得が高い順にソート
      gains.sort(reverse=True)

      # Open: 親と繋ぐため、子は最大1つまでしか選べない
      if gains:
        val_open = base_sum + max(0, gains[0])
      else:
        val_open = base_sum

      # Closed: 親と繋がないため、子は最大2つまで選べる
      # 基本的に1つ選ぶ場合(val_open)以上にはなる
      val_closed = val_open

      if len(gains) >= 2:
        # 上位2つの利得が正なら両方採用
        if gains[0] > 0 and gains[1] > 0:
          take_two = base_sum + gains[0] + gains[1]
          if take_two > val_closed:
            val_closed = take_two

      return val_open, val_closed

    # 根を1として探索開始
    _, max_tree_edges = dfs(1, -1)

    # コスト計算
    # 木の辺の本数 k = max_tree_edges
    # コスト = k*a + (n-1-k)*b
    ans = max_tree_edges * a + (n - 1 - max_tree_edges) * b
    print(ans)

if __name__ == '__main__':
  solve()
