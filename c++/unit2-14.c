// #include<stdio.h>
// int main(){
//     for(int i=1;i<=5;i++){
//         if(i==3){
//             break;
//         }
//         printf("%d ",i);
//     }
// }

#include<stdio.h>
int main(){
    for(int i=1;i<=5;i++){
        for(int j=i;j<=5;j++){
            if(i==3 && j==3){
            break;
            }
            printf("%d ",j);
        }
        printf("%d\n",i);
    }
}