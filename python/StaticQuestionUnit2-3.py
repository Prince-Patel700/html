reg_no=int(input())
is_com = False
if reg_no<=3:
    print("Sorry")
else:
    if reg_no > 1:
        for i in range(2,reg_no):
            if reg_no % i == 0:
                is_com = True
                break
    if is_com:
        print("Composite")