#include <stdio.h>
static double amat(double h1, double h2) {
    return h1 * 1 + (1 - h1) * (h2 * 100 + (1 - h2) * 100000);
}
int main(void)
{
    double c[2][2] = { {0.90, 0.990}, {0.98, 0.999} };
    for (int i = 0; i < 2; i++) {
        double h1 = c[i][0], h2 = c[i][1], base = amat(h1, h2);
        printf("case %c base %.3f ns | cache +1%%: %.3f (saves %.3f) | "
               "memory +0.1%%: %.3f (saves %.3f)\n", 'A' + i, base,
               amat(h1 + 0.01, h2), base - amat(h1 + 0.01, h2),
               amat(h1, h2 + 0.001), base - amat(h1, h2 + 0.001));
    }
    return 0;
}
