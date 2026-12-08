#include <stdio.h>
#include<stdlib.h>

void my_square(int x, int y) {
    int row;
    int col;

    if (x <= 0 || y <= 0) {
        return;
    }

    row = 1;
    while (row <= y) {
        col = 1;
        while (col <= x) {
            if ((row == 1 || row == y) && (col == 1 || col == x)) {
                putchar('o');
            }
            else if (row == 1 || row == y) {
                putchar('-');
            }
            else if (col == 1 || col == x) {
                putchar('|');
            }
            else {
                putchar(' ');
            }
            col++;
        }
        putchar('\n');
        row++;
    }
}

int main(int ac, char **av) {
    int x;
    int y;

    if (ac != 3)
        return (0);

    x = atoi(av[1]);
    y = atoi(av[2]);
    my_square(x, y);
    return 0;
}