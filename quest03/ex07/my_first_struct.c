#include<stdio.h>

#ifndef STRUCT_INTEGER_ARRAY
#define STRUCT_INTEGER_ARRAY
typedef struct s_integer_array
{
    int size;
    int* array;
} integer_array;
#endif

void my_first_struct(integer_array* param_1) {
    int i = 0;
    if (param_1 == 0) {
        return;
    }
    printf("%d\n", param_1->size);
    if (param_1->array == 0) {
        return;
    }
    while (i < param_1->size) {
        printf("%d\n", param_1->array[i]);
        i++;
    }
}