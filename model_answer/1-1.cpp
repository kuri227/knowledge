# include<iostream>
# include<vector>

const int maxn = 200001;
std:: vector < int > G[maxn];
long long n, a, b;
int chain = 0;

bool dfs(int u, int p) {
    int cnt = 0;
    for (int i=0; i < G[u].size(); ++i) {
        int v = G[u][i];
        if (v != p) {
            bool flag = dfs(v, u);
            if (flag) cnt ++;
        }
    }
    if (cnt == 1) return true;
    if (cnt == 2) {
        chain ++;
        return false;
    }
    if (cnt == 0) return true;
    if (cnt > 2) {
        chain ++;
        chain += cnt - 2;
        return false;
    }

    return false;
}

int main()
{
    std:: cin >> n >> a >> b;
    for (int i=1; i < n; ++i) {
        int a, b;
        std:: cin >> a >> b;
        G[a].push_back(b);
        G[b].push_back(a);
    }
    if (a >= b) {
        bool flag = false;
        for (int i=1; i <= n; ++i)
        if (G[i].size() == n - 1) flag = true;
        if (flag) std:: cout << a + (n-2) * b;
        else std:: cout << (n - 1) * b;
    }
    else {
        bool flag = dfs(1, 0);
        if (flag) chain ++;
        std:: cout << (chain - 1) * b + (n - chain) * a << "\n";
    }
}
