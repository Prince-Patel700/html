function compareNumbers() {
    let n1 = document.getElementById("num1").value;
    let n2 = document.getElementById("num2").value;
    n1 = parseFloat(n1);
    n2 = parseFloat(n2);
    if (n1>n2) {
        document.getElementById("result").innerHTML = n1 + " is greater than " + n2;
    }
    else if (n1==n2) {
        document.getElementById("result").innerHTML = n1 + " is equal to " + n2;
    }
    else if (n1<n2) {
        document.getElementById("result").innerHTML = n1+ " is smaller than " + n2;
    }
}