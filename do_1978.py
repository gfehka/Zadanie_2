f=open('perepis.txt', 'r')
L=f.readlines()

for i in range(len(L)-1):
    L[i]=L[i][:len(L[i])-1]
for i in L:
    if int(i[len(i)-4:len(i)])<1978:
        print(i)
