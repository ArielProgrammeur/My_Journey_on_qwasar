#include<stdio.h>

int my_isupper(char param) {
    if(param >= 'A' && param <= 'Z') {
        return 1;
    }
    return 0;
}