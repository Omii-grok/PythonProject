import random
import matplotlib.pyplot as plt


ac=0
x=[]
y=[]

for i in range(365):
    x.append(i+1)
    bet = random.randint(1,10)

    lucky_draw = random.randint(1,10)
    print("count:""Bet = ",bet)
    print("lucky_draw = ",lucky_draw)


    if bet == lucky_draw:
        ac= ac + 900 - 100

    else:
        ac = ac - 100

    y.append(ac)
    print( "acc in end:" ,ac)
plt.plot(x,y)
plt.show()




