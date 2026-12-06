#include<stdio.h>
char* my_strncpy(char* param_1, char* param_2, int param_3) {
    int i = 0;
    if (param_1 == 0 || param_2 == 0 || param_3 < 0) {
        return param_1;
    }
    while (i < param_3 && param_2[i] != '\0') {
        param_1[i] = param_2[i];
        i++;
    }
    while (i < param_3) {
        param_1[i] = '\0';
        i++;
    }
    param_1[param_3] = '\0';
    return param_1;
}