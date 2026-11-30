#include<stdio.h>

int my_isdigit(char nbr){
    if(nbr >= '0' && nbr <= '9') {
        return 1;
    }
    return 0;
}