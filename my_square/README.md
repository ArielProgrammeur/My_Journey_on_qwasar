# Welcome to My Square
***

## Task
The goal of this project is to build a C program that draws rectangle or square in ASCII using a width ('x) and a height ('y) passed as command-line arguments.

## Description
I solved the problem by validating the command-line arguments to prevent invalid input and segmentation faults, converting the width and height with `atoi`, and iterating over each row and column.

## Installation
Compile the source file using `gcc`:
```bash
    gcc -Wall -Wextra -Werror ex00/my_square.c -o my_square
```

## Usage
Run the compiled binary with two positive integers representing width (x) and height (y) :
```
    ./my_square 5 5
```

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
