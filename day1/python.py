# positive & negative

a=int(input())
if a>0:
    print("positive")
else:
    print("not positive")
    print("end")

# person reaching to ground floor and 1 st floor

a=int(input())
if a > 50:
    print("go to ground floor")
else:
    print("go to  1st floor")

# lucky

n=input()
if n[0] == n[len(n)-1]:
    print("lucky")
else:
    print("super lucky")

# vote

a=int(input())
if a>50:
    print("ground")
elif 50>a>=18:
    print("1st floor")
else:
    print("not eligible for vote")

# winding mission

token=int(input())  #10 20 else:invalid
brand=input()   # 20 = = mazza sprite cocola waterbottel
if token == 10:
    print("chips")
elif token == 20:
    if brand=="m":
        print("mazza")
    elif brand=="s":
        print("sprite")
    else:
        print("invalid brand")
else:
    print("invalid token")

# count

a=int(input())
counter=0
while counter<3:
    a=a+1
    print(a)
    counter = counter+1
    
# palindrome

n=int(input())
s=n[::-1]
if n==s:
    print("palindrome")
else:
    print("not palindrome")

# prime number

n=int(input())
count=0
for i in range(1,n+1):
    if(n%i==0):
        count=count+1
if count==2:
    print("prime")
else:
    print("not prime")

# palindrome using while or two pointer method
n=input()
i=0
j=len(n)-1
while(i<=j):
    if n[i]==n[j]:
        i+=1
        j-=1
        is_palindrome=True
    else:
        is_palindrome=False
        break
print("palindrome" if is_palindrome else "not palindrome")

#prime number using for
n=5
is_prime=True
for i in range(2,n):
    if n%i==0:
        is_prime=False
print("is a prime" if is_prime else "is not prime")



