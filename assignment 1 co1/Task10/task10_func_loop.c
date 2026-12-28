#include <stdio.h>
static volatile long value = 42;
__attribute__((noinline)) long ordinary(void) { return value; }
int main(void)
{
    long sum = 0;
    for (long i = 0; i < 1000000; i++) sum += ordinary();
    printf("done %d\n", sum > 0);
    return 0;
}
