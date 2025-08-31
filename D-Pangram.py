def pangram(text):
	alphabets=set("abcdefghijklmnopqrstuvwxyz")
	text=text.lower()
	if set(alphabets)<=set(text):
		return "YES"
	return "NO"
t=int(input())
n=input()
print(pangram(n))