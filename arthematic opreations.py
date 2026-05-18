Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a=1
>>> b=3
>>> print(a is not b)
True
>>> a=1
>>> b=1
>>> print( a is not b)
False
>>> a=1
>>> b=1
>>> print( b is a)
True
>>> b = 12
>>> a = 12
>>> print(a is b)
True
>>> print(b is a)
True
>>> b = 257
>>> a = 257
>>> print(b is a)
False
>>> a=10
>>> b=10
>>> print(id(a),id(b))
140725742527688 140725742527688
>>> print in([1,2,3,4])
False
>>> a = [1,2,3,4]
>>> b = [1,2,3,4]
>>> print(a==b)
True
>>> a=45
>>> b=3
>>> print(a>>b)
5
>>> a=56
>>> b=6
>>> print(a<<b)
3584
>>> a=11
>>> b=1
