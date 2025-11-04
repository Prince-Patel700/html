#include <iostream>
using namespace std;

int main(){

    int n,m;
    cin >> n >> m;
    for(int i=0; i<n; i++){
        char ch = 'A' + i;
        for(int j=0; j<m; j++){
            cout << ch << " ";
        }
        cout << endl;
    }


    return 0;
}