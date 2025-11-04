#include<iostream>
using namespace std;
int main(){

    int n;
    cout<<"enter a number";
    cin>>n;
    if (n>=18) {
        cout<<"you can vote\n";
    }else{
        cout<<"you can't vote\n";
    }

    return 0; 
}