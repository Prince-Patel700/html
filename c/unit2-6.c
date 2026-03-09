#include<stdio.h>
#include<math.h>
int main(){
    int a,d,count=0;
    double res=0.0;
    printf("enter:");
    scanf("%d",&a);
    int temp=a;
    int org=a;
    while(a!=0){
        a=a/10;
        count++;
    }
    while(temp!=0){
        d = temp%10;
        res += pow(d,count);
        temp = temp/10;
        
    }
    if(org==res){
        printf("armstrong %d",org);
    }
    else{
        printf("not armstrong");
    }
}