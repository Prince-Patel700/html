Taxrate = 0.20
std = 10000
dep = 3000
grossincome = int(input())
no_of_dep = int(input())
taxable = grossincome-std-(dep*no_of_dep)
tax = taxable*Taxrate
print(tax)