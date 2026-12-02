#include<stdio.h>

void my_swap(int* param_1, int* param_2) {
    int tmp;

    if (param_1 != 0 && param_2 != 0) {
        tmp = *param_1;
        *param_1 = *param_2;
        *param_2 = tmp;
    }
}