#define _DEFAULT_SOURCE
#include <stdio.h>
#include <unistd.h>
#include <sys/syscall.h>
int main(void)
{
    long sum = 0;
    for (long i = 0; i < 1000000; i++) sum += syscall(SYS_getpid);
    printf("done %d\n", sum > 0);
    return 0;
}
