#include<stdio.h>
int main(){
    int n;
    scanf("%d",&n);
    if(n%2==0){
        printf("no. is even");
    }
    else if(n%5==0){
        printf("no.is div by 5");
    }
    else if(n%7==0){
        printf("no. is div by 7");
    }
    else{
        printf("no. is odd,not div 5 and 7");
    }
}