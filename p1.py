import keyword
print(keyword.kwlist)
a=(10,20,'b','b',10)
a={'a':[10,20,30],'b':40}
print(a['a'][-2])
a='hello'
print(a[2:3+1:1])
print(a[2:4])
print(a[1:4])
a="Good Morning"
"rnin"
print(a[7:11])
print(a[-5:-2+1])
print(a[-5:-1])
a="Hello"
print(a[3:1-1:-1])
print(a[-2:-5:-1])
print(a[-4::-1])
a="Good Morning"
'mng'
print(a[5:11+1:3])
print(a[-7::3])
'nr '
print(a[-2:-8:-1])
"""a=eval(input("Enter:"))
print(a, type(a))

b=eval(input("Enter list : "))
if len(b)==5:
       print("list has 5 digits")
else:
    print("it is not has 5")"""
print(ord('a'))
print(chr(65))
print(ord('A'))
print(chr(ord('A')+32))
ch=input("enter:")
if "A"<=ch<="Z":
    print("Upper")
elif "a"<=ch<="z":
        print("Lower")
else:
            print("not an alphabet")
i=1
while i<=50:
    print(i)
    i+=2
n=int(input("Enter num:"))
rev=0
while n>0:
    rev=rev*10+n%10
    n//=10
print(rev)
for i in range(1,6):
    for j in range(1,6):
        print('*',end=' ')
    print()
for i in range(1,6):
    for j in range(1,6):
        if i>=j:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
                
a="happy birthday"
'htr'

print(a[-4:-7:-1])
def convert(s,out):
    for i in s:
        if 'a'<=i<='z':
            out+=chr(ord(i)-32)
        else:
            out+=i
    return out
print(convert(input("enter a string:"),''))
def convert():
    s=input("Enter")
    out=''
    for i in s:
        if 'a'<=i<='z':
            out+=chr(ord(i)-32)
        else:
            out+=i 
    return out
print(convert()) 