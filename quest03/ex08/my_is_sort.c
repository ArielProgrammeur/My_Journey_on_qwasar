#include<stdbool.h>

#ifndef STRUCT_INTEGER_ARRAY
#define STRUCT_INTEGER_ARRAY
typedef struct s_integer_array
{
    int size;
    int* array;
} integer_array;
#endif

bool my_is_sort(integer_array* param_1) {
    int i = 0;
    bool ascending = true;
    bool descending = true;

    if (param_1 == 0) {
        return false;
    }
    if (param_1->size <= 1) {
        return true;
    }
    if (param_1->array == 0) {
        return false;
    }
    while (i < param_1->size - 1) {
        if (param_1->array[i] > param_1->array[i + 1]) {
            ascending = false;
        }
        if (param_1->array[i] < param_1->array[i + 1]) {
            descending = false;
        }
        i++;
    }
    return ascending || descending;
}