#include<stdio.h>
int main(){
    int n1,n2;
    printf("enter:");
    scanf("%d %d",&n1,&n2);
    char symp;
    printf("enter symp(+,-,*,/):");
    scanf(" %c",&symp);
    switch(symp){
        case '+':
            printf("addition = %d",n1+n2);
            break;
        case '-':
            printf("subtraction = %d",n1-n2);
            break;
        case '*':
        printf("product = %d",n1*n2);
            break;
        case '/':
            if (n2==0){
                printf("error:Zero division");
            }
            else{
                printf("div = %d",n1/n2);
            }
            break;
            default:
                printf("invalid symp");
    }
}