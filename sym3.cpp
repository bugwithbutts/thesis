#include<bits/stdc++.h>
using namespace std;

const int N = 1e9;

double cost_t(const vector<int>& comb, const vector<int>& st = {0, 0, 0}) {
    random_device rd;
    mt19937 gen(rd());
    discrete_distribution<> d({445, 376, 109, 70});
    int n = 3;
    long long sum = 0;
    vector<int> state = st;
    for(int step = 0; step < N; step++) {
        int coin = d(gen);
        if(coin == 0) {
            state[0]++;
        }
        else if(state[coin - 1]){
            state[coin - 1]--;
        }
        int msk = 0;
        for(int i = 1; i < n; i++) {
            msk += (state[i] << (i - 1));
        }
        if(msk + 1 <= comb.size() && max(state[0] - 1, 0) >= comb[msk]) {
            for(int i = 1; i < n; i++) {
                if(!state[i]) {
                    state[i] = 1;
                    state[0]--;
                    break;
                }
            }
        }
        for(auto to: state) {
            sum += to;
        }
    }
    return 1.0 * sum / N;
}

const int T = 8;
void solve() {
    vector<tuple<double, int, int, int>> ans;
    for(int i = 1; i <= T; i++) {
        for(int j = 1; j <= T; j++) {
            for(int k = 1; k <= T; k++) {
                double res = cost_t({i, j, k});
                ans.push_back({res, i, j, k});
            }
        }
    }
    sort(ans.begin(), ans.end());
    ofstream out("log_sym3");
    for(auto [a, b, c, d]: ans) {
        out << a << " " << b << " " << c << " " << d << endl;
    }
    out.close();
}

signed main() { 
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cout << fixed;
    srand(time(NULL));
    cout.precision(12);

    solve();
} 
