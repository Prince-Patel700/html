#include<stdio.h>
int main() {
    int a = 10;
    printf("Memory size = %u", sizeof(a));
    float price = 75.55;
    printf("\nMemory size = %u", sizeof(price));
    double salary = 105.50;
    printf("\nMemory size = %u", sizeof(salary));
    return 0;
}