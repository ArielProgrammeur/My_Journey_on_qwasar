# Welcome to My Roman Numerals Converter
***

## Task
The goal is to convert a standard integer into its Roman numeral string representation.

## Description
I solved this by ordering Roman numeral value and subtraction pairs from largest to smallest.
Iterating through each pair while the remaining number is greater than or equal to the value.
Appending the corresponding symbol, and subtracting the value until reaching zero.  

## Installation
No external dependencies or build step are required beyond python 3.

## Usage
To use the converter, you can call the function directly in python:
```
    from my_roman_numerals_converter import my_roman_numerals_converter
    print(my_roman_numerals_converter(20))
    print(my_roman_numerals_converter(256))
```

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
