#include<bits/stdc++.h>
using namespace std;

const int N = 1e9;

double cost_t(const int comb, const vector<int>& st = {0, 0}) {
    random_device rd;
    mt19937 gen(rd());
    discrete_distribution<> d({450, 500, 50});
    int n = 2;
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
        if(state[1] == 0 && max(state[0] - 1, 0) >= comb) {
            state[1] = 1;
            state[0]--;
        }
        for(auto to: state) {
            sum += to;
        }
    }
    return 1.0 * sum / N;
}

const int T = 10;
void solve() {

    // for(int i = 0; i < 10; i++) {
    //     cout << cost_t(6) << endl;
    // }

    // return;

    vector<double> ans;
    for(int i = 1; i <= T; i++) {
        double res = cost_t(i);
        ans.push_back(res);
    }
    ofstream out("log_sym2");
    for(auto to: ans) {
        out << to << endl;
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
