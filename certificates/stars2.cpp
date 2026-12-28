// O-stars by plain backtracking on bitsets (second enumeration, to compare with stars_dlx.cpp).
// usage: stars2 CNF.tr n TABLE.txt OUT   (TABLE: n rows of the Cayley table, see table.py)
// Untrusted: completeness of the list is the subject of the cover formula (cover.py, covertree2.cpp); see notes.md.
#include <cstdio>
#include <vector>
#include <bitset>
#include <cstdlib>
using namespace std;
typedef bitset<144> B;
int n; vector<int> var; vector<B> mk; vector<vector<int>> bycell; B target; FILE *out; long long cnt = 0;
vector<int> chosen;
void rec(const B &cov, const vector<int> &cand) {
  if (cov == target) { for (size_t i = 0; i < chosen.size(); i++) fprintf(out, i ? " %d" : "%d", var[chosen[i]]); fprintf(out, "\n"); cnt++; return; }
  // cand = transversals disjoint from cov (exactly those still usable)
  vector<int> k(n * n, 0);
  for (int i : cand) for (int c = 0; c < n * n; c++) if (mk[i][c]) k[c]++;
  int bestc = -1, bestk = 1 << 30;
  for (int c = 0; c < n * n; c++) if (target[c] && !cov[c]) { if (k[c] < bestk) { bestk = k[c]; bestc = c; } }
  if (bestk == 0) return;
  for (int i : cand) if (mk[i][bestc]) {
    vector<int> nc; for (int j : cand) if ((mk[j] & mk[i]).none()) nc.push_back(j);
    chosen.push_back(i); rec(cov | mk[i], nc); chosen.pop_back();
  }
}
int main(int argc, char **argv) {
  n = atoi(argv[2]);
  vector<vector<int>> T(n, vector<int>(n));
  FILE *tf = fopen(argv[3], "r"); if (!tf) { printf("no table\n"); return 2; } for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) fscanf(tf, "%d", &T[i][j]); fclose(tf);
  FILE *f = fopen(argv[1], "r"); int v = 0; bycell.assign(n * n, {});
  while (true) { vector<int> t(n); int ok = 1; for (int x = 0; x < n; x++) if (fscanf(f, "%d", &t[x]) != 1) { ok = 0; break; }
    if (!ok) break; v++; if (t[0] != 0) continue;
    B b; for (int x = 1; x < n; x++) b[x * n + t[x]] = 1; var.push_back(v); mk.push_back(b); }
  for (int x = 1; x < n; x++) for (int y = 1; y < n; y++) if (T[x][y] != 0) target[x * n + y] = 1;
  for (size_t i = 0; i < mk.size(); i++) for (int c = 0; c < n * n; c++) if (mk[i][c]) bycell[c].push_back(i);
  vector<int> all; for (size_t i = 0; i < mk.size(); i++) all.push_back(i);
  out = fopen(argv[4], "w"); rec(B(), all); fclose(out); printf("stars %lld\n", cnt);
}
