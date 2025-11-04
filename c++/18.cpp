#include<iostream>
using namespace std;
int main(){
    int sum = 0;
    int n;
    cout<<"enter a number ";
    cin>>n;
    while (n>0){
        sum+=n;
        n--;
    }

    cout<<"The sum is: "<<sum;

    return 0; 
}