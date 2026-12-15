#include <stdarg.h>
#include <unistd.h>

int write_single_char(unsigned char c) {
    return ((int)write(1, &c, 1));
}

int write_string_arg(char *str) {
    int index;
    int written;

    if (str == ((void *)0)) {
        return (write_string_arg("(null)"));
    }
    index = 0;
    written = 0;

    while  (str[index] != '\0') {
        written += write_single_char((unsigned char)str[index]);
        index++;
    }
    return (written);
}

int write_signed_decimal(int number) {
    long value;
    int written;
    value = (long)number;
    written = 0;

    if (value < 0) {
        written += write_single_char('-');
        value = -value;
    }
    if (value >= 10) {
        written += write_signed_decimal((int)(value/10));
    }
    written += write_single_char((unsigned char)((value % 10) + '0'));
    return written;
}

int write_unsigned_in_base(unsigned long value, unsigned int base, char *alphabet) {
    int written;
    written = 0;

    if (value >= (unsigned long)base) {
        written += write_unsigned_in_base(value / (unsigned long)base, base, alphabet);
    }
    written += write_single_char((unsigned char)alphabet[value % (unsigned long)base]);
    return (written);
}

int write_pointer_hex(void *ptr) {
    int written;

    if (ptr == ((void *)0)) {
        return (write_string_arg("(nil)"));
    }
    written = 0;
    written += write_string_arg("0x");
    written += write_unsigned_in_base((unsigned long)ptr, 16, "0123456789abcdef");
    return (written);
}

int process_specify(char specify, va_list args) {
    if (specify == 'd') {
        return (write_signed_decimal(va_arg(args, int)));
    }
    if (specify == 'o') {
        return (write_unsigned_in_base((unsigned long )va_arg(args, unsigned int), 8, "01234567"));
    }
    if (specify == 'u') {
        return (write_unsigned_in_base((unsigned long )va_arg(args, unsigned int), 10, "0123456789"));
    }
    if (specify == 'x') {
        return (write_unsigned_in_base((unsigned long )va_arg(args, unsigned int), 16, "0123456789ABCDEF"));
    }
    if (specify == 'c') {
        return (write_single_char((unsigned char)va_arg(args, int)));
    }
    if (specify == 's') {
        return (write_string_arg(va_arg(args, char *)));
    }
    if (specify == 'p') {
        return (write_pointer_hex(va_arg(args, void *)));
    }
    return 0;
}

int my_printf(char * restrict format, ...) {
    va_list args;
    int index;
    int total_written;

    if (format == ((void *)0)) {
        return -1;
    }
    va_start(args, format);
    index = 0;
    total_written = 0;

    while (format[index] != '\0') {
        if (format[index] == '%' && format[index + 1] != '\0') {
            index++;
            total_written += process_specify(format[index], args);
        }
        else {
            total_written += write_single_char((unsigned char)format[index]);
        }
        index++;
    }
    va_end(args);
    return (total_written);
}

