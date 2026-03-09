#include<stdio.h>
int main(){
    int i=1,n;
    printf("enter:");
    scanf("%d",&n);
    do{
        printf("%d \n",i*n);
        i++;
    }while (i<=10);
    
}