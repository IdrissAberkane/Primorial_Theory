"""Three Xs per V and a surplus. Exhausted trit cylinders and two exact-cost continuations.

The C99 kernel keeps the dense rows up to 16 trits and refines only the
unresolved cylinders thereafter. The computation uses no numerical cutoff.
"""
from pathlib import Path
import subprocess
import tempfile


KERNEL = r"""
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { MAXV = 9, WORKERS = 8 };
typedef uint64_t U;
typedef uint8_t Count;
static Count *row[MAXV+1];
static U power[29];
static int dense;

static void check(int ok) {
    if (!ok) {
        fputs("Failed CH09 flight check\n", stderr);
        exit(1);
    }
}

static Count *blank(U n) {
    Count *a = calloc(n, sizeof(Count));
    check(a != NULL);
    return a;
}

/* Half-coordinate u. V maps u to 4u-1. X at 3a or 3a+1 maps to
   2a or 4a+1. A residue of zero denotes the full positive cylinder. */
static void extend(int k) {
    U n = power[k], h = n/3;
    for (int v=0; v<=MAXV; ++v) {
        Count *a = blank(n);
        for (U i=0; i<h; ++i) {
            a[3*i] = row[v][(2*i)%h];
            a[3*i+1] = row[v][(4*i+1)%h];
        }
        if (v>0) {
            for (U i=0, b=n-1; i<n; ++i) {
                unsigned c = a[i] + row[v-1][b];
                a[i] = c<2 ? c : 2;
                b += 4;
                while (b>=n) b-=n;
            }
        }
        free(row[v]);
        row[v] = a;
    }
}

/* Inputs and outputs are nonnegative. Reduce a value below 4n. */
static U mod4(U a, U n) {
    if (a>=2*n) a-=2*n;
    if (a>=n) a-=n;
    return a;
}

/* Split on the first action. Moduli cannot exceed 3^28, and all
   intermediate expressions involve at most four times that modulus. */
static unsigned births(U a, int k, int v) {
    if (k==dense) return row[v][a];
    unsigned c = 0;
    if (a%3!=2) {
        U b = (a%3==0 ? 2*(a/3) : 4*(a/3)+1);
        c = births(mod4(b,power[k-1]),k-1,v);
    }
    if (c<2 && v>0) c += births(a==0 ? power[k]-1 : mod4(4*a-1,power[k]),k,v-1);
    return c<2 ? c : 2;
}

/* All workers read the same dense tables. Each gets disjoint residues
   and writes only its own counters. The partition has no mathematical role. */
typedef struct {
    Count *bad;
    U start, stop, total[10];
    int extra;
} Part;

static void refine(Part *p, U a, int j) {
    int k = 3*j+p->extra;
    if (births(a,k,j)>=2) return;
    ++p->total[j];
    if (j<MAXV)
        for (U r=0; r<27; ++r) refine(p,a+r*power[k],j+1);
}

static void *scan(void *data) {
    Part *p = data;
    for (U i=p->start; i<p->stop; ++i)
        if (p->bad[i])
            for (U r=0; r<27; ++r) refine(p,i+r*power[dense],6);
    return NULL;
}

static void sparse(Count *bad, int extra, U *survivors) {
    U n = power[dense];
    Part parts[WORKERS] = {0};
    pthread_t workers[WORKERS];
    for (int i=0; i<WORKERS; ++i) {
        parts[i].bad = bad;
        parts[i].extra = extra;
        parts[i].start = n*i/WORKERS;
        parts[i].stop = n*(i+1)/WORKERS;
        check(!pthread_create(&workers[i],NULL,scan,&parts[i]));
    }
    for (int i=0; i<WORKERS; ++i) {
        check(!pthread_join(workers[i],NULL));
        for (int j=6; j<=MAXV; ++j) survivors[j]+=parts[i].total[j];
    }
}

static void terminal_cases(void) {
    /* The dense exact cells (2,2), (5,3) extend (15,5) to
       (17,7), (20,8) by concatenation. Test only exceptions. */
    U exceptions=0;
    for (U i=0; i<power[15]; ++i) {
        if (row[5][i]==0) {
            ++exceptions;
            for (U j=0; j<9; ++j) check(births(i+j*power[15],17,7)>0);
            for (U j=0; j<243; ++j) check(births(i+j*power[15],20,8)>0);
        }
    }
    check(exceptions==39115);
}

int main(void) {
    power[0] = 1;
    for (int k=1; k<=28; ++k) power[k]=3*power[k-1];
    for (int j=0; j<=MAXV; ++j) row[j]=blank(1);
    row[0][0]=1; /* empty word only, no terminal V */
    Count *bad[2]={blank(1),blank(1)};
    bad[0][0]=bad[1][0]=1;
    U survivors[2][10] = {0};
    for (int k=1; k<=16; ++k) {
        dense = k;
        extend(k);
        if (k==9) {
            U missing=0;
            for (U i=0; i<power[k]; ++i) missing += row[4][i]==0;
            check(missing==8 && row[4][1349]==0);
        }
        if ((k+4)%3==0) {
            int v=(k+4)/3;
            for (U i=0; i<power[k]; ++i) check(row[v][i]>0);
        }
        if (k==15) terminal_cases();
        if (k>=3 && k%3<=1) {
            int j=k/3, e=k%3;
            Count *next=blank(power[k]);
            for (U i=0; i<power[k]; ++i)
                if (bad[e][j==1 ? 0 : i%power[k-3]] && row[j][i]<2) {
                    next[i]=1;
                    ++survivors[e][j];
                }
            free(bad[e]);
            bad[e]=next;
            if (j==5) sparse(next,e,survivors[e]);
        }
    }
    const U want[2][10] = {
        {0,23,307,3553,31304,150301,199747,20012,23,0},
        {0,70,1101,14963,155300,971324,2182600,622449,3123,0}
    };
    for (int e=0; e<=1; ++e) {
        for (int j=1; j<=MAXV; ++j) check(survivors[e][j]==want[e][j]);
        free(bad[e]);
    }
    for (int j=0; j<=MAXV; ++j) free(row[j]);
    puts("PASS | CH09 exact flights | 3v-4 for v=2..8, eight exceptions at (9,4), 39115 at (15,5)");
    puts("PASS | CH09 pairs at (3j,j) | survivors 23,307,3553,31304,150301,199747,20012,23,0");
    puts("PASS | CH09 pairs at (3j+1,j) | survivors 70,1101,14963,155300,971324,2182600,622449,3123,0");
    return 0;
}
"""


def verify():
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / 'flight'
        subprocess.run(['cc', '-std=c99', '-Wall', '-Wextra', '-Werror', '-O3', '-pthread',
                        '-x', 'c', '-', '-o', str(exe)], input=KERNEL,
                       text=True, check=True)
        subprocess.run([str(exe)], check=True)


if __name__ == '__main__':
    verify()
