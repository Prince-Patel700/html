// #include<stdio.h>
// int main(){
//     int n=10;
//     A:
//     printf("%d ",n);
//     n=n-1;
//     if(n>0)
//         goto A;
// }
//write a factorial sum of digits.
#include<stdio.h>
void factorialSum(int n){
    int f=1, sum=0,temp=n;
    while(temp>0){
        f=f*temp;
        sum=sum+f;
        temp--;
    }
    printf("The factorial sum is: %d",sum);
}
int main(){
    int n;
    printf("Enter a number: ");
    scanf("\n%d",&n);
    factorialSum(n);
}