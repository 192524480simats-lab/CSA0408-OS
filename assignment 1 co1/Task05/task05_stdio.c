#include <stdio.h>
#include <string.h>
int main(void)
{
    FILE *fp = fopen("events.log", "w");
    if (!fp) return 1;
    fputs("train 12 arrived\nplatform 2 clear\ndoors closed\n"
          "signal green\nno fault\n", fp);
    fclose(fp);
    fp = fopen("events.log", "r");
    if (!fp) return 1;
    char line[64]; long lines = 0, bytes = 0;
    while (fgets(line, sizeof line, fp)) {
        size_t len = strlen(line);
        bytes += (long)len;
        if (len && line[len - 1] == '\n') lines++;
    }
    fclose(fp);
    printf("lines %ld, bytes %ld\n", lines, bytes);
    remove("events.log"); return 0;
}
