#include<stdio.h>
int csn(int n){
    int org=n,d,fact=1,s=0;
    while(n!=0){
        fact=1;
        d=n%10;
        for(int i=1;i<=d;i++){
            fact = fact*i;
        }
        s = s+fact;
        n=n/10;
    }
    if (org==s){
        printf("%d is strong no.",org);
    }
    else{
        printf("Not strong no.");
    }

}
int main(){
    csn(145);
}