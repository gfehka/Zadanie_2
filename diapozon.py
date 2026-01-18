f=open('perepis.txt', 'r')
L=f.readlines()
x=int(input())
y=int(input())
for i in range(len(L)-1):
    L[i]=L[i][:len(L[i])-1]
for i in L:
    if x<int(i[len(i)-4:len(i)])<y:
        print(i)
