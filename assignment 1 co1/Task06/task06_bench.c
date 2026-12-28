#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <time.h>
#include <unistd.h>
#include <spawn.h>
#include <pthread.h>
#include <sys/wait.h>
extern char **environ;
#define N 1000
static double now(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + t.tv_nsec / 1e9;
}
static void *job(void *arg) { return arg; }
int main(void)
{
    char *args[] = { "true", NULL };
    double s = now();
    for (int i = 0; i < N; i++) {
        pid_t p = fork();
        if (p < 0) { perror("fork"); return 1; }
        if (p == 0) { execv("/bin/true", args); _exit(127); }
        waitpid(p, NULL, 0);
    }
    printf("fork+exec   : %.3f s\n", now() - s);
    s = now();
    for (int i = 0; i < N; i++) {
        pid_t p;
        if (posix_spawn(&p, "/bin/true", NULL, NULL, args, environ)) return 1;
        waitpid(p, NULL, 0);
    }
    printf("posix_spawn : %.3f s\n", now() - s);
    s = now();
    for (int i = 0; i < N; i++) {
        pthread_t t;
        if (pthread_create(&t, NULL, job, NULL)) return 1;
        pthread_join(t, NULL);
    }
    printf("threads     : %.3f s (empty function, no new program)\n", now() - s);
    return 0;
}
