// Writes a text DRAT proof for the cover formula (cover.py) directly, without a SAT solver.
// The proof follows the exact-cover search tree: at each node pick the uncovered target cell q
// with fewest compatible transversals through O, branch on them; in post-order emit the lemma
// NOT(path) for every node except complete stars (whose clause NOT S is in the cover formula).
// Each lemma is RUP: under the path, incompatible transversals are falsified by the AMO of a
// shared cell, the compatible ones by the children's lemmas, so the ALO clause of q is falsified.
// The root lemma is the empty clause. Nothing here is trusted: drat-trim checks the proof.
// usage: covertree CNF.tr n TABLE.txt PROOF.drat
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <bitset>
#include <algorithm>
using namespace std;
typedef bitset<144> B;
int n; vector<int> var; vector<B> mk; vector<vector<int>> bycell; B target; FILE *out;
long long nodes = 0, stars = 0, lemmas = 0; vector<int> path;
void emit() {
  for (int v : path) fprintf(out, "%d ", -v);
  fprintf(out, "0\n"); lemmas++;
}
// UP-closure simulation (weaker than real unit propagation on the cover formula):
// a target cell with no compatible transversal -> conflict; with exactly one -> that one is forced.
// A node is a leaf (lemma NOT path) as soon as the closure reaches a conflict or a complete star
// (then the formula's clause NOT S is falsified).
void rec(B cov, vector<int> cand) {
  nodes++;
  vector<int> k(n * n);
  while (true) {
    if (cov == target) { stars++; emit(); return; }
    fill(k.begin(), k.end(), 0);
    for (int i : cand) for (int c = 0; c < n * n; c++) if (mk[i][c]) k[c]++;
    int bestc = -1, bestk = 1 << 30;
    for (int c = 0; c < n * n; c++) if (target[c] && !cov[c] && k[c] < bestk) { bestk = k[c]; bestc = c; }
    if (bestk == 0) { emit(); return; }
    if (bestk >= 2) break;
    int f = -1; for (int i : cand) if (mk[i][bestc]) { f = i; break; }
    vector<int> nc; for (int j : cand) if ((mk[j] & mk[f]).none()) nc.push_back(j);
    cov |= mk[f]; cand.swap(nc);
  }
  int bestc = -1, bestk = 1 << 30;
  for (int c = 0; c < n * n; c++) if (target[c] && !cov[c] && k[c] < bestk) { bestk = k[c]; bestc = c; }
  for (int i : cand) if (mk[i][bestc]) {
    vector<int> nc; for (int j : cand) if ((mk[j] & mk[i]).none()) nc.push_back(j);
    path.push_back(var[i]); rec(cov | mk[i], nc); path.pop_back();
  }
  emit();
}
int main(int argc, char **argv) {
  n = atoi(argv[2]);
  vector<vector<int>> T(n, vector<int>(n));
  FILE *tf = fopen(argv[3], "r"); if (!tf) { printf("no table\n"); return 2; }
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (fscanf(tf, "%d", &T[i][j]) != 1) return 2;
  fclose(tf);
  FILE *f = fopen(argv[1], "r"); int v = 0; bycell.assign(n * n, {});
  while (true) { vector<int> t(n); bool ok = true; for (int x = 0; x < n; x++) if (fscanf(f, "%d", &t[x]) != 1) { ok = false; break; }
    if (!ok) break; v++; if (t[0] != 0) continue;
    B b; for (int x = 1; x < n; x++) b[x * n + t[x]] = 1; var.push_back(v); mk.push_back(b); }
  for (int x = 1; x < n; x++) for (int y = 1; y < n; y++) if (T[x][y] != 0) target[x * n + y] = 1;
  for (size_t i = 0; i < mk.size(); i++) for (int c = 0; c < n * n; c++) if (mk[i][c]) bycell[c].push_back(i);
  vector<int> all; for (size_t i = 0; i < mk.size(); i++) all.push_back(i);
  out = fopen(argv[4], "w"); rec(B(), all); fclose(out);
  printf("nodes %lld stars %lld lemmas %lld\n", nodes, stars, lemmas);
}
