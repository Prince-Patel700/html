#include<iostream>
using namespace std;
int main(){

    int n;
    int oddsum =0;
    //int i=1;
    cout<<"enter a number ";
    cin>>n;
    //for (int i = 1; i <=n; i+=2)
    //{
      //  oddsum+=i;
    //}
    //cout<<"The sum is: "<<oddsum<<endl;

    //while(n>0){
       // if(n%2!=0){
          //  oddsum+=n;
        //}
      //  n--;
    //}
   // cout<<"the sum :"<<oddsum<<endl;
    
    do{
        if(n%2!=0){
            oddsum+=n;
        }
        n--;
    }while(n>0);
    cout<<"the sum is:"<<oddsum<<endl;
    return 0;
}