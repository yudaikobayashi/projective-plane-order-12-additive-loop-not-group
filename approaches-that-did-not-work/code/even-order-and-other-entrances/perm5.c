// Permanent of the incidence matrix of PG(2,5) (31 x 31), Ryser with Gray code, exact in __int128. One thread.
#include <stdio.h>
#include <stdint.h>
#define Q 5
#define N 31
int main(void) {
    int pts[N][3], np = 0;
    for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) for (int c = 0; c < Q; c++) {
        int v[3] = {a, b, c}, f = 0;
        for (int i = 0; i < 3; i++) if (v[i]) { f = v[i]; break; }
        if (f == 1) { pts[np][0] = a; pts[np][1] = b; pts[np][2] = c; np++; }
    }
    static int A[N][N];
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++)
        A[i][j] = ((pts[i][0]*pts[j][0] + pts[i][1]*pts[j][1] + pts[i][2]*pts[j][2]) % Q == 0);
    int rows[N] = {0};
    __int128 total = 0;
    uint32_t prev = 0;
    for (uint32_t k = 1; k < (1u << N); k++) {
        uint32_t g = k ^ (k >> 1), d = g ^ prev;
        int b = __builtin_ctz(d);
        if (g >> b & 1) { for (int i = 0; i < N; i++) rows[i] += A[i][b]; }
        else            { for (int i = 0; i < N; i++) rows[i] -= A[i][b]; }
        prev = g;
        __int128 p = 1;
        for (int i = 0; i < N; i++) { if (!rows[i]) { p = 0; break; } p *= rows[i]; }
        if (p) { if ((N - __builtin_popcount(g)) & 1) total -= p; else total += p; }
    }
    unsigned long long hi = (unsigned long long)(total / 1000000000000ULL), lo = (unsigned long long)(total % 1000000000000ULL);
    printf("q=5 N=31 per=%llu%012llu mod3=%d mod9=%d\n", hi, lo, (int)(total % 3), (int)(total % 9));
    return 0;
}
