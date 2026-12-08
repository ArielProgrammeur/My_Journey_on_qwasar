#include <stdio.h>
#include <unistd.h>
#include <fcntl.h>

#define BUF_SIZE 4096

static void display_file(const char *filepath) {
    int fld;
    char buf[BUF_SIZE];
    ssize_t bytes_read;

    fld = open(filepath, O_RDONLY);
    if (fld < 0) {
        perror(filepath);
        return;
    }
    while ((bytes_read = read(fld, buf, BUF_SIZE)) > 0) {
        write(1, buf, (size_t)bytes_read);
    }

    if (bytes_read < 0) {
        perror(filepath);
    }
    close(fld);
}

int main(int ac, char **av) {
    int i;

    if (ac < 2) {
        return (0);
    }
    i = 1;
    
    while (i < ac) {
        display_file(av[i]);
        i++;
    }
    return 0;
}