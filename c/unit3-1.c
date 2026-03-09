//write a user defined fn, to compute the cubic sum of its digits.
#include<stdio.h>
void cubicSum(int n){
    int sum=0,temp=n;
    while(temp>0){
        int digit = temp % 10;
        sum = sum + (digit * digit * digit);
        temp = temp / 10;
    }
    printf("The cubic sum of the digits is: %d",sum);
}
int main(){
    int n;
    printf("Enter a number: ");
    scanf("%d",&n);
    cubicSum(n);
}