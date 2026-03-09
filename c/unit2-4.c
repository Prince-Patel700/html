#include<stdio.h>
int main(){
    int n,digit=0,rev;
    printf("enter:");
    scanf("%d",&n);
    while(n!=0){
        digit=n%10;
        n=n/10;
        rev=rev*10+digit;
        printf("%d ",digit);
        printf("%d ",rev);
    }
}

