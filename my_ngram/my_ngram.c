#include <stdio.h>

static void count_string(const char *str, int *counts) {
    int i;
    i = 0;
    while (str[i] != '\0') {
        counts[(unsigned char)str[i]]++;
        i++;
    }
}

static void print_counts(const int *counts) {
    int idx;
    idx = 0;

    while (idx < 256) {
        if (counts[idx] > 0) {
            printf("%c:%d\n", idx, counts[idx]);
        }
        idx++;
    }
}

int main(int ac, char **av) {
    int counts[256];
    int i;

    if (ac < 2) {
        return (0);
    }

    i = 0;
    while (i < 256) {
        counts[i] = 0;
        i++;
    }

    i = 1;
    while (i < ac) {
        count_string(av[i], counts);
        i++;
    }
    print_counts(counts);
    return (0);
}