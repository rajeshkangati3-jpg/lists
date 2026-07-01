Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]

a=[2,5.6,"python",6+9j,True,False]
print(a)
[2, 5.6, 'python', (6+9j), True, False]
type(a)
<class 'list'>
b=4
type(b)
<class 'int'>
c=[6]
type(c)
<class 'list'>
#append
a=["python","java","c","c++"]
a.append("DSA")
print(a)
['python', 'java', 'c', 'c++', 'DSA']
a.append(["ml","ai"])
print(a)
['python', 'java', 'c', 'c++', 'DSA', ['ml', 'ai']]
#extend
a=["ml","ai
   
SyntaxError: unterminated string literal (detected at line 1)
a=["ml","Ai","ds"]
   
a.extend(["c","c++","python"])
   
print(a)
   
['ml', 'Ai', 'ds', 'c', 'c++', 'python']
#insert()
   
b=["vij","hyd"]
   
d.insert(1,"vzg")
   
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    d.insert(1,"vzg")
NameError: name 'd' is not defined. Did you mean: 'id'?
b.insert(1,"vzg")
   
print(b)
   
['vij', 'vzg', 'hyd']
#index()
   
a=["black","pink","blue","red","yellow"]
   
a.index("blue")
   
2
a.count("l")
   
0
a.count("p")
   
0
a.count("red")
   
1
b=a.copy()
   
print(b)
   
['black', 'pink', 'blue', 'red', 'yellow']
#sort()
   
a=["grapes","apple","mango","banana","orange"]
   
a.sort()
   
print(a)
   
['apple', 'banana', 'grapes', 'mango', 'orange']
b=[2,4,7,9,10,5,6,28,20]
   
b.sort()
   
print(b)
   
[2, 4, 5, 6, 7, 9, 10, 20, 28]
[2, 4, 5, 6, 7, 9, 10, 20, 28]
   
[2, 4, 5, 6, 7, 9, 10, 20, 28]
#reverse()
   
a=[2,5,6,7,9,4,3,1,50,80]
   
a.reverse()
   
print(a)
   
[80, 50, 1, 3, 4, 9, 7, 6, 5, 2]
b=["java","CSS","html","python","DSA"]
   
b.reverse
   
<built-in method reverse of list object at 0x0000022E5292F500>
print(b)
   
['java', 'CSS', 'html', 'python', 'DSA']
b.reverse()
   
print(b)
   
['DSA', 'python', 'html', 'CSS', 'java']
#pop()
   
a=["c","c++","java"]
   
a.pop()
   
'java'
print(a)
   
['c', 'c++']
a.pop(2)
   
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a.pop(2)
IndexError: pop index out of range
a.pop(1)
...    
'c++'
>>> print(a)
...    
['c']
>>> b=["pop","del","list"]
...    
>>> b.remove("pop")
...    
>>> print(b)
...    
['del', 'list']
>>> b.remove("del")
...    
>>> print(b)
...    
['list']
>>> #len
...    
>>> a=["pooja","rajesh","sai","prem"]
...    
>>> a
...    
['pooja', 'rajesh', 'sai', 'prem']
>>> len(a)
...    
4
>>> a.clear()
...    
>>> print(a)
...    
[]
>>> b=[]
...    
>>> b.append("hello")
...    
>>> print(b)
...    
['hello']
>>> a="rajesh"
...    
>>> len(a)
...    
6
>>> a=["rajesh"]
...    
