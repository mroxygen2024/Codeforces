t=int(input())
for i in range(t):
	n=input()
	if len(n)>10:
		k=n[0] + str(len(n)-2) + n[-1]
		print(k)
	else:
		print(n)