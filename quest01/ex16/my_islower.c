#include<stdio.h>

int my_islower(char param) {
    if (param >= 'a' && param <= 'z') {
        return 1;
    }
    return 0;
}