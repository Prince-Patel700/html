#include<iostream>
using namespace std;
int main(){

    int n;
    cout<<"enter  number";
    cin>>n;
    if (n>=90){
        cout<<"A\n";

    }else if (n>=80 && n<90){
        cout<<"B\n";
    }else if (n>=70 && n<80){
        cout<<"C\n";
    }else if (n>=60 && n<70){
        cout<<"D\n";
    }else if (n>=50 && n<60){
        cout<<"E\n";
    }

    return 0; 
}