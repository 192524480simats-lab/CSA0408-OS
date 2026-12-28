#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc != 3) { fprintf(stderr, "usage: %s FILE BUFSIZE\n", argv[0]); return 1; }
    size_t size = strtoul(argv[2], NULL, 10);
    char *buf = size ? malloc(size) : NULL;
    int fd = open(argv[1], O_RDONLY);
    if (!buf || fd < 0) { perror("setup"); return 1; }
    long calls = 0, bytes = 0, lines = 0;
    ssize_t n;
    do {
        n = read(fd, buf, size); calls++;
        for (ssize_t i = 0; i < n; i++) if (buf[i] == '\n') lines++;
        if (n > 0) bytes += n;
    } while (n > 0);
    printf("size %ld, buffer %zu, lines %ld, read() calls %ld\n",
           bytes, size, lines, calls);
    close(fd); free(buf); return 0;
}
