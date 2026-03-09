#include<stdio.h>
int main(){
    int roll;
    float fee;
    char status;
    printf("Enter details: ");
    scanf("%d %f %c", &roll, &fee, &status);
    printf("Rollno=%d", roll);
    printf("\nFee=%.2f", fee);
    return 0;
}