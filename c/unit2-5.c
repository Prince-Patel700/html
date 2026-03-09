#include<stdio.h>
int main(){
    int a,b,c=0;
    printf("enter:");
    scanf("%d",&a);
    int org=a;
    while(a!=0){
        b=a%10;
        c = b+(c*10);
        a = a/10;
    }
    if(org==c){
        printf("palindrome");
    }
    else{
        printf("not palindrome");
    }
}