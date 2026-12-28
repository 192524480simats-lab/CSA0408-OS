#define _GNU_SOURCE
#include <stdio.h>
#include <time.h>
#include <unistd.h>
#include <sys/syscall.h>
#define N 1000000
static double ns(struct timespec a, struct timespec b) {
    return (b.tv_sec - a.tv_sec) * 1e9 + (b.tv_nsec - a.tv_nsec);
}
int main(void)
{
    struct timespec a, b, t;
    clock_gettime(CLOCK_MONOTONIC, &a);
    for (int i = 0; i < N; i++) clock_gettime(CLOCK_REALTIME, &t);
    clock_gettime(CLOCK_MONOTONIC, &b);
    printf("vDSO clock_gettime    : %.1f ns/call\n", ns(a, b) / N);
    clock_gettime(CLOCK_MONOTONIC, &a);
    for (int i = 0; i < N; i++) syscall(SYS_clock_gettime, CLOCK_REALTIME, &t);
    clock_gettime(CLOCK_MONOTONIC, &b);
    printf("syscall clock_gettime : %.1f ns/call\n", ns(a, b) / N);
    return 0;
}
