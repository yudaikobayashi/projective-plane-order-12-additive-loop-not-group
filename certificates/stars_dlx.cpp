// O-stars by Knuth's Dancing Links (exact cover of the target cells by transversals through O).
// usage: stars_dlx CNF.tr n TABLE.txt OUT       Output format = stars2 (gen2 variable numbers).
// Untrusted: completeness of the list is certified by the cover formula (cover.py) + SAT proof.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct Node { int L, R, U, D, C, row; };
vector<Node> nd; vector<int> sz; vector<int> rowvar; vector<int> sol; FILE *out; long long cnt = 0;
int newnode() { nd.push_back(Node()); return nd.size() - 1; }
void cover(int c) {
  nd[nd[c].R].L = nd[c].L; nd[nd[c].L].R = nd[c].R;
  for (int i = nd[c].D; i != c; i = nd[i].D)
    for (int j = nd[i].R; j != i; j = nd[j].R) { nd[nd[j].D].U = nd[j].U; nd[nd[j].U].D = nd[j].D; sz[nd[j].C]--; }
}
void uncover(int c) {
  for (int i = nd[c].U; i != c; i = nd[i].U)
    for (int j = nd[i].L; j != i; j = nd[j].L) { sz[nd[j].C]++; nd[nd[j].D].U = j; nd[nd[j].U].D = j; }
  nd[nd[c].R].L = c; nd[nd[c].L].R = c;
}
void search() {
  if (nd[0].R == 0) { for (size_t i = 0; i < sol.size(); i++) fprintf(out, i ? " %d" : "%d", rowvar[sol[i]]); fprintf(out, "\n"); cnt++; return; }
  int c = -1, best = 1 << 30;
  for (int j = nd[0].R; j != 0; j = nd[j].R) if (sz[j] < best) { best = sz[j]; c = j; }
  if (best == 0) return;
  cover(c);
  for (int r = nd[c].D; r != c; r = nd[r].D) {
    sol.push_back(nd[r].row);
    for (int j = nd[r].R; j != r; j = nd[j].R) cover(nd[j].C);
    search();
    for (int j = nd[r].L; j != r; j = nd[j].L) uncover(nd[j].C);
    sol.pop_back();
  }
  uncover(c);
}
int main(int argc, char **argv) {
  int n = atoi(argv[2]);
  vector<vector<int>> T(n, vector<int>(n));
  FILE *tf = fopen(argv[3], "r"); if (!tf) { printf("no table\n"); return 2; }
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (fscanf(tf, "%d", &T[i][j]) != 1) return 2;
  fclose(tf);
  vector<int> colof(n * n, -1); int ncol = 0;
  for (int x = 1; x < n; x++) for (int y = 1; y < n; y++) if (T[x][y] != 0) colof[x * n + y] = ++ncol;
  nd.reserve(2000000);
  newnode(); // header 0
  sz.assign(ncol + 1, 0);
  for (int c = 1; c <= ncol; c++) { int k = newnode(); nd[k].U = nd[k].D = k; nd[k].C = k; }
  for (int c = 0; c <= ncol; c++) { nd[c].R = (c + 1) % (ncol + 1); nd[c].L = (c + ncol) % (ncol + 1); }
  FILE *f = fopen(argv[1], "r"); int v = 0;
  while (true) {
    vector<int> t(n); bool ok = true;
    for (int x = 0; x < n; x++) if (fscanf(f, "%d", &t[x]) != 1) { ok = false; break; }
    if (!ok) break; v++; if (t[0] != 0) continue;
    int row = rowvar.size(); rowvar.push_back(v); int first = -1, prev = -1;
    for (int x = 1; x < n; x++) {
      int c = colof[x * n + t[x]]; if (c < 0) { printf("bad transversal\n"); return 2; }
      int k = newnode(); nd[k].C = c; nd[k].row = row;
      nd[k].D = c; nd[k].U = nd[c].U; nd[nd[c].U].D = k; nd[c].U = k; sz[c]++;
      if (first < 0) { first = k; nd[k].L = nd[k].R = k; }
      else { nd[k].L = prev; nd[k].R = first; nd[prev].R = k; nd[first].L = k; }
      prev = k;
    }
  }
  out = fopen(argv[4], "w"); search(); fclose(out); printf("stars %lld\n", cnt);
}
