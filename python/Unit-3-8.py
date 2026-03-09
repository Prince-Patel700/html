def gro_dis():
    total = 0
    n = int(input())
    for i in range(1,n+1):
        price = int(input())
        total += price
    print(total)

    if total>500:
        discount = total - total*0.2
    elif 200<=total<=500:
        discount = total - total*0.1
    else:
        return total
    print(total)
    print(discount)
gro_dis()

'''atm withdrawl system (balance,amount)
if amount is not in multiple of 100,till please enter amount in milt of 100
if amount>balance invalid transacgtion 
withdrawl successful , updated balance and trans. processing
clarge 10rs per transction.'''

def atm(balance,amount):
    if amount % 100 !=0:
        print("Please enter in the multiple of 100")
    elif amount>balance:
        print("Invalid transaction")
        return balance
    else:
        balance -=(amount +10)
        print(amount)
        return balance
bal = int(input())
amount = int(input())
print(f"the remaining amount {atm(bal,amount)}")