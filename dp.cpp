#include<bits/stdc++.h>
using namespace std;

const int N = 1000;
const int M = N + 11;
const int mod = 1e9+7;
double dp[N][M][8];
double opt[N][M][8];
double lam = 0.27;
double mu1 = 0.505;
double mu2 = 0.145;
double mu3 = 0.08;

void solve() {
    for(int i = 0; i < 8; i++) {
        for(int j = 0; j < M; j++) {
            dp[0][j][i] = __builtin_popcount(i) + j;
            opt[0][j][i] = __builtin_popcount(i) + j;
        }
    }
    for(int i = 1; i < N; i++) {
        for(int j = 0; j < M; j++) {
            for(int msk = 0; msk < 8; msk++) {
                if(N - i + 10 < j) continue;
                dp[i][j][msk] = j + __builtin_popcount(msk) + lam * opt[i - 1][j + 1][msk] + mu1 * opt[i - 1][j][msk^(msk&4)]
                    + mu2 * opt[i - 1][j][msk ^ (msk&2)] + mu3 * opt[i - 1][j][msk^(msk&1)];
            }
        }
        for(int j = 0; j < M; j++) {
            for(int msk = 0; msk < 8; msk++) {
                if(N - i + 10 < j) continue;
                opt[i][j][msk] = dp[i][j][msk];
                for(int nw = 0; nw < 8; nw++) {
                    int dlt = 0;
                    if((nw|(nw^msk)) == nw && (dlt = __builtin_popcount(nw) - __builtin_popcount(msk)) <= j) {
                        opt[i][j][msk] = min(opt[i][j][msk], dp[i][j - dlt][nw]);
                    }
                }
            }
        }
    }
    ofstream out("log_dp");
    for(int j = 0; j < 10; j++) {
        for(int msk = 0; msk < 8; msk++) {
            out << j << " " << bitset<3>(msk) << " " << dp[N - 1][j][msk] << endl;
        }
        out << endl;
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
