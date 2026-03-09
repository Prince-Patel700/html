//find the prime no.
#include<stdio.h>
int main(){
    int i=2,n,a=0;
    printf("enter no.");
    scanf("%d",&n);
    if(n<2){
        printf("Invalid input");
    }
    else{
        for(i;i<=n/2;i++){
            if(n%i==0){
                a=1;
                break;
            }
        }
        if(a==0){
            printf("prime no.");
        }
        else{
            printf("not prime no.");
        }
    }
}