//print table use of do while loop
#include<stdio.h>
int main(){
    int i=1,n;
    printf("enter no.");
    scanf("%d",&n);
    do{
        printf("%d\n",n*i);
        i++;
    }while(i<=10);
}