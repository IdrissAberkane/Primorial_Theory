/*
 * CH09.THM015, example at v = 19, q = 3. Optional independent census.
 * cc -O3 -std=c11 Certificates/ch09_census19.c -o /tmp/census19 && /tmp/census19
 * The two walks enumerate the same finite tree. One uses u and follows whole
 * horizontal columns. The other uses odd x and follows each V-ray in turn.
 */
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>

enum { limit = 19 };
static uint64_t row[limit+1], half[limit+1][3], odd[limit+1][3];
static uint64_t largest;
static unsigned longest;

static void increment(uint64_t *a) {
    if (*a == UINT64_MAX) abort();
    ++*a;
}

/* Entry just after a V. Include the endpoint even if X is blocked. */
static void column(uint64_t u, unsigned v) {
    for (unsigned j = 0; ; ++j) {
        if (u > UINT64_MAX/4 || j > 10000) abort();
        if (u > largest) largest = u;
        if (j > longest) longest = j;
        increment(&row[v]);
        if (v < limit) column(4*u-1, v+1);
        if (u%3 == 2) return;
        u = (u%3 == 0 ? 2*u : 4*u-1)/3;
        increment(&half[v][u%3]);
    }
}

/* Enter at 5 or at a new birth. A call produces all children on its ray. */
static void ray(uint64_t x, unsigned v, unsigned depth) {
    if (depth > 10000) abort();
    for (;;) {
        if (x > (UINT64_MAX-1)/4) abort();
        if (x%3 != 0) {
            uint64_t y = (x%3 == 2 ? 2*x-1 : 4*x-1)/3;
            increment(&odd[v][((y+1)/2)%3]);
            ray(y, v, depth+1);
        }
        if (v == limit) return;
        x = 4*x+1;
        ++v;
    }
}

int main(void) {
    uint64_t sum[3]={0};
    column(3,1);
    ray(5,1,0);
    puts("v       a_v        N(0)       N(1)       N(2)");
    for (unsigned v=1; v<=limit; v++) {
        uint64_t all = 1;
        for (unsigned b=0; b<3; b++) {
            if (half[v][b] != odd[v][b] || half[v][b] > UINT64_MAX-sum[b]) abort();
            sum[b] += half[v][b];
            if (sum[b] > UINT64_MAX-all) abort();
            all += sum[b];
        }
        if (row[v] != all) abort();
        printf("%2u %10"PRIu64" %10"PRIu64" %10"PRIu64" %10"PRIu64"\n",
               v, row[v], sum[0], sum[1], sum[2]);
    }
    if (sum[0]!=211553190 || sum[1]!=211539628 || sum[2]!=211546112) abort();
    printf("PASS | maximal u = %"PRIu64", maximal column length in Xs = %u\n",
           largest,longest);
}
