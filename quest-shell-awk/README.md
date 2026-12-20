# Welcome to Quest Shell Awk
***

## Task
The goal of this project is to practice text processing and pattern filtering in a Unix/Linux terminal using `awk`, including regular expression matching, field counting (`NF`), and output redirection (`>`)

## Description
I downloaded `awkard.txt` as `input.txt` at the project root and generated the expected output files:
- **ex00(`my_search_with_awk.txt`)**: Filtered lines containing `is` using `awk '/is/' input.txt > ex00/my_search_with_awk.txt`.
- **ex01(`my_more_complex_search_with_awk.txt`)**: Filtered lines containing at most 2 fields using `awk 'NF <= 2' input.txt > ex01/my_more_complex_search_with_awk.txt`.

## Installation
No extra installations is required on a standard Unix/Linux environment with `wget` and `awk` available in the terminal 

## Usage
From the project root directory to run theb project:
```bash
    cat ex00/my_search_with_awk.txt
    cat ex01/my_more_complex_search_with_awk.txt
```

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
