// Certified cube-and-conquer driver on the CaDiCaL library.
// usage: cc CNF CUBES PROOF.drat LOG
// Loads F = CNF once, traces a binary DRAT proof of everything. For each cube (a line of
// positive/negative literals) solves F under the cube as assumptions; if UNSAT, writes the
// lemma "not cube" into the proof (it is RUP: the failed-assumption conflict is derived by
// unit propagation over clauses present in the proof) and adds it to the solver.
// Finally solves F with all those lemmas and no assumptions; the empty clause ends the proof.
// The DRAT proof is to be checked against the original CNF only (drat-trim), so nothing in
// this driver or in the cube list is trusted for the UNSAT conclusion.
#include "cadical.hpp"
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <fstream>
#include <sstream>
#include <ctime>
using namespace std;

static void put_varint(FILE *f, unsigned u) {
  while (u > 127) { fputc((u & 127) | 128, f); u >>= 7; }
  fputc(u, f);
}
static void put_lit(FILE *f, int lit) {
  unsigned u = 2u * (unsigned)abs(lit) + (lit < 0);
  put_varint(f, u);
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: cc CNF CUBES PROOF LOG\n"); return 2; }
  CaDiCaL::Solver s;
  FILE *pf = fopen(argv[3], "wb");
  if (!pf) return 2;
  s.set("binary", 1);
  for (int a = 5; a < argc; a++) { string o(argv[a]); size_t e = o.find('=');
    if (e == string::npos || !s.set(o.substr(0, e).c_str(), atoi(o.substr(e + 1).c_str()))) { fprintf(stderr, "bad option %s\n", argv[a]); return 2; } }
  s.trace_proof(pf, argv[3]);
  int maxvar = 0;
  const char *err = s.read_dimacs(argv[1], maxvar, 1);
  if (err) { fprintf(stderr, "read: %s\n", err); return 2; }
  vector<vector<int>> cubes;
  { ifstream in(argv[2]); string line;
    while (getline(in, line)) { istringstream is(line); vector<int> c; int l;
      while (is >> l) c.push_back(l); if (!c.empty()) cubes.push_back(c); } }
  FILE *lg = fopen(argv[4], "w");
  for (auto &c : cubes) for (int l : c) s.freeze(abs(l));
  clock_t t0 = clock();
  for (size_t i = 0; i < cubes.size(); i++) {
    for (int l : cubes[i]) s.assume(l);
    int r = s.solve();
    if (r == 10) {
      fprintf(lg, "SAT at cube %zu\n", i);
      FILE *m = fopen((string(argv[4]) + ".model").c_str(), "w");
      for (int v = 1; v <= maxvar; v++) fprintf(m, "%d\n", s.val(v) > 0 ? v : -v);
      fclose(m); fclose(lg); s.close_proof_trace(); return 10;
    }
    if (r != 20) { fprintf(lg, "UNKNOWN at cube %zu\n", i); fclose(lg); return 1; }
    s.flush_proof_trace();
    fflush(pf);
    fputc('a', pf);
    for (int l : cubes[i]) put_lit(pf, -l);
    fputc(0, pf);
    fflush(pf);
    for (int l : cubes[i]) s.add(-l);
    s.add(0);
    if (i % 200 == 0 || i < 20 || i + 1 == cubes.size()) {
      fprintf(lg, "cube %zu/%zu unsat, cpu %.1f s\n", i + 1, cubes.size(), double(clock() - t0) / CLOCKS_PER_SEC);
      fflush(lg);
    }
  }
  for (auto &c : cubes) for (int l : c) s.melt(abs(l));
  int r = s.solve();
  fprintf(lg, "final solve without assumptions: %d (20 = UNSAT), cpu %.1f s\n", r, double(clock() - t0) / CLOCKS_PER_SEC);
  if (r == 10) {
    FILE *m = fopen((string(argv[4]) + ".model").c_str(), "w");
    for (int v = 1; v <= maxvar; v++) fprintf(m, "%d\n", s.val(v) > 0 ? v : -v);
    fclose(m);
  }
  fclose(lg);
  s.close_proof_trace();
  return r;
}
