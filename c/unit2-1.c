#include<stdio.h>
int main(){
    int n;
    printf("enter:");
    scanf("%d",&n);
    if(n>0){
        if(n%5==0){
            if(n%3==0){
                printf("%d is div by 3 and 5",n);
            }
            else{
                printf("%d is div by 5 not by 3",n);
            }
        }
        else{
            printf("%d is not div by 5",n);
        }
    }
    else{
        printf("no. is negative or zero");
    }

}