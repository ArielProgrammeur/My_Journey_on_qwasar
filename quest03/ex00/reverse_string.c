#include<stdio.h>

char* reverse_string(char* param_1) {
    int len = 0;
    int start = 0;
    int end;
    char tmp;

    if(param_1 == 0) {
        return 0;
    }
    while (param_1[len] != '\0') {
        len++;
    }
    end = len -1;
    while (start < end) {
        tmp =param_1[start];
        param_1[start] = param_1[end];
        param_1[end] = tmp;
        start++;
        end--;
    }
    return param_1;
}