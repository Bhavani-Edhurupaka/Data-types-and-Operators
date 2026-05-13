Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Data types
#Integer
a=5555
type(a)
<class 'int'>
a=4.9
<class 'int'>a
SyntaxError: invalid syntax
#float
a=6.9
type(a)
<class 'float'>
#String
a="hello"
print(a)
hello
type(a)
<class 'str'>
a-'Hello'
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a-'Hello'
TypeError: unsupported operand type(s) for -: 'str' and 'str'
a='hello'
type(a)
<class 'str'>
a='''Hello'''
type(a)
<class 'str'>
a=True
type(a)
<class 'bool'>
a=4=7j
SyntaxError: cannot assign to literal
a=4+7j
type(a)
<class 'complex'>
a=4i=7
SyntaxError: invalid decimal literal
type(a)
<class 'complex'>
<class 'str'>
SyntaxError: invalid syntax
#data type conversions
#int
int(3)
3
int(6.9)
6
int("sreshta")
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    int("sreshta")
ValueError: invalid literal for int() with base 10: 'sreshta'
int(3+7j)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    int(3+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
#float
float(9)
9.0
float(5)
5.0
float(6.9)
6.9
float()"sreshta"
SyntaxError: invalid syntax
float=("sreshta")
float=("sreshta")float("sreshta")
SyntaxError: invalid syntax
float()"sreshta"
SyntaxError: invalid syntax
float("sreshta")
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    float("sreshta")
TypeError: 'str' object is not callable
float(6+7j)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    float(6+7j)
TypeError: 'str' object is not callable
float(True)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    float(True)
TypeError: 'str' object is not callable
#String
str()0
SyntaxError: invalid syntax
str(0)
'0'
str(9.0)
'9.0'
str("sreshta")
'sreshta'
str(5=8j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
str(5+6j)
'(5+6j)'
complex(8)
(8+0j)
complex(8.0)
(8+0j)
complex("sreshta")
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    complex("sreshta")
ValueError: complex() arg is a malformed string
complex(6=8j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
complex(8+9j)
(8+9j)
#bool
bool(9)
True
bool(9.0)
True
bool("sreshta")
True
bool(9=7j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
bool(9+6j)
True
bool(True)
True
#OPERATORS
#arithmetic operators
a=4
b=2
print(a+b)
6
print(a-b)
2
print(a*b)
8
print(a//b)
2
print(a/b)
2.0
print(a**b)
16
print(a%b)
0
#Assignment operators
a=6
b=9
b+=6
b
15
b+=a
b
21
b-=7
b
14
b-=8
b
6
b*=6
b
36
b//=7
b
5
b=**8
SyntaxError: invalid syntax
b
5
b**=8
#COMPARISION PERATORS
a=7
b=8
a<b
True
a>b
False
a==b
False
a!=b
True
a>=b
False
a<=b
True
#LOGICAL OPERATORS
a=8
b=9
a<b and a>b
False
a>=b and a<=b
False
a!=b and a==b
False
a<b or a>b
True
a<=b or a>=b
True
a!=b and a==b
False
a>b not a<b
SyntaxError: invalid syntax
not true
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not True
False
not False
True
#IDENTIFY OPRATORS
a=8
if type(a)is int:
    print("True")

    
True
if type(a) is not int:
    ptint("false")

    
srt="hello"
if type(str) is str:
    print("treue")

...     
>>> a="hello"
>>> if type(a) is str:
...     prtint("True")
... 
...     
Traceback (most recent call last):
  File "<pyshell#130>", line 2, in <module>
    prtint("True")
NameError: name 'prtint' is not defined. Did you mean: 'print'?
>>> print("True")
True
>>> if type(a) is not str:
...     print("hello")
... 
...     
>>> #MEMBERSHIP OPERATOR
...     
>>> a=7,8,9
>>> if 7 in a:
...     print(a)
... 
...     
(7, 8, 9)
>>> if 7 in not a:
...     
SyntaxError: invalid syntax
>>> if 6 in a:
...     print("hhh")
...     if 20 not in a:
...         print(a)
a="sreshta","Divya","helo"
SyntaxError: invalid syntax
b="sreshta","divya"
if "sreshta" in b:
    print(b)

    
('sreshta', 'divya')
if "sreshta" not in b:
    print("hhh")
