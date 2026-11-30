#include<stdio.h>

int my_isalpha(char param){
    if((param >= 'a' && param <= 'z') || (param >= 'A' && param <= 'Z')) {
        return 1;
    } 
    return 0;
}