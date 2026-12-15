# Welcome to My Printf
***

## Task
Record a modular `my_printf` function in C (`int my_printf(char * restrict format, ...)`) that write formatted output to `stdout`and returns the total number of written characters, support litteral charactere and `%d`, `%o`, `%u`, `%x`, `%c`, `%s` and `%p`, conversion without global or `static` variables.

## Description
Implemented `my_printf` in `my_printf.c` using `write` and `<stdarg.h>` (`va_start`, `va_arg`, `va_end`) :
- Parses `format` character by character and dispatch scpecifiers to dedicated helper function (`%d` signed decimal, `%o` unsigned octal, `%u` unsigned decimal, `%x` unsigned hexadecimal, `%c` single character, `%s` null-terminated string, and `%p` pointer address).
- Avoids global variables, `static` variables, forbiden function, and complex macros, and verifies memory safety with `-Wall -Wextra -Werro` and `-g3 -fsanitize=address`.

## Installation
No installation or build step is required. To compile and test locally with strict warnings and AddressSanitizer:
````bash
    gcc -Wall -Wextra -Werror -g3 -fsanitize=address my_printf.c
    ./my_printf
````

## Usage
TODO - How does it work?
```
./my_project argument1 argument2
```

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
