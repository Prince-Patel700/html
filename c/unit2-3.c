#include<stdio.h>
int main(){
    int n,i=0;
    printf("enter:");
    scanf("%d",&n);
    while(n!=0){
        n=n/10;
        i++;
    }
    printf("number of digits = %d",i);
}

