'''psh = float(input())
now = int(input())

efh =  psh+now * now-psh 
print(efh)'''

initialpopulation = int(input())
growthrate = int(input())
growthcycle = int(input())
totaltime = int(input())
totalpopulation = initialpopulation * growthrate ** (totaltime / growthcycle)
print(int(totalpopulation))