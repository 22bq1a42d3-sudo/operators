Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#arithmatic
a=4
b=6
a
4
print(a+b)
10
print(a-b)
-2
print(a*b)
24
print(a/b)
0.6666666666666666
print(a//b)
0
print(a**b)
4096
print(a%b)
4
a
4
b
6
a+=b
a
10
a-=b
a
4
a*=b
a
24
a//=b
a
4
a/=b
a
0.6666666666666666
a,b=9,3
a
9
b
3
b+=a
b
12
#comparision
a,b=10,20
a
10
b
20
a,b
(10, 20)
a<b
True
b<a
False
a>b
False
a<=b
True
b<=a
False
a==b
False
a!=b
True
b!=a
True
#Logical
a=5
b=8
a<b and b>a
True
a>b and b>a
False
a<=b or b>=a
True
a==b and b!=a
False
a!=b
True
not True
False
not False
True
#identify
a=5
if type(a) is int:
    print("Yes")

    
Yes
if type(a) is not float:
    print("Correct")

    
Correct
>>> is_raining=True
>>> if is_raining:
...     print("Yaah")
... 
...     
Yaah
>>> #Membership
>>> a=1,5,9,3,4
>>> if 5 in a:
...     print(5)
... 
...     
5
>>> if 9 in a:
...     print("ohh")
... 
...     
ohh
>>> if 3 not in a:
...     print("woww")
... 
...     
>>> #Bitwise
...     
>>> a=2
>>> b=6
>>> a&b
2
>>> bin(2)
'0b10'
>>> bin(6)
'0b110'
>>> a=2
>>> b=8
>>> a|b
10
>>> ~a
-3
>>> a=1
>>> b=4
>>> a^b
5
>>> a=5
>>> b=8
>>> a^b
13
