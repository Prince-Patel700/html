//write a fn for armstrong number.
#include<stdio.h>
void armstrong(int n){
    int s=0,d=n;
    while(d>0){
        int r=d%10;
        s=s+(r*r*r);
        d=d/10;
    }
    if(s==n){
        printf("Armstrong number\n");
    }
    else{
        printf("Not an Armstrong number\n");
    }
}
int main(){
    int n;
    printf("Enter a no: ");
    scanf("%d",&n);
    armstrong(n);
}