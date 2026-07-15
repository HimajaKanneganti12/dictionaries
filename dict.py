Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}
a={"name":"pooja","year":2026,"month":7}
print(a)
{'name': 'pooja', 'year': 2026, 'month': 7}
a={"name":"himaja","year":2026,"month":7}
print(a)
{'name': 'himaja', 'year': 2026, 'month': 7}
type(a)
<class 'dict'>
#methods
#keys
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['himaja', 2026, 7])
a.items()
dict_items([('name', 'himaja'), ('year', 2026), ('month', 7)])
b={"name","year"}
type(b)
<class 'set'>
#update
a={"year":2026,"month":"july","date":14}
a.update({"time":2})
a
{'year': 2026, 'month': 'july', 'date': 14, 'time': 2}
a.update({"time":2},{"day":"tue"})
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a.update({"time":2},{"day":"tue"})
TypeError: update expected at most 1 argument, got 2
a.update({"time":2,"day":tue"})
          
SyntaxError: unterminated string literal (detected at line 1)
a.update({"time":2,"day":"tue"})
          
a
          
{'year': 2026, 'month': 'july', 'date': 14, 'time': 2, 'day': 'tue'}
a={"name":"himaja","city":"gntr"}
          
a.setdefault("mail","himaja@gmail.com")
          
'himaja@gmail.com'
a
          
{'name': 'himaja', 'city': 'gntr', 'mail': 'himaja@gmail.com'}
a={"state":"ap","country":"india"}
          
a.pop("country")
          
'india'
a
          
{'state': 'ap'}
a.popitem()
          
('state', 'ap')
a
          
{}
a={"colour":"yellow","food":"yippee"}
          
a.copy()
          
{'colour': 'yellow', 'food': 'yippee'}
b=a.copy()
          
b
          
{'colour': 'yellow', 'food': 'yippee'}
len(a)
          
2
a={"name":"himaja",:"city":"gntr","name":"himaja"}
          
SyntaxError: invalid syntax
a={"name":"himaja","city":"gntr","name":"himaja"}
          
print(a)
          
{'name': 'himaja', 'city': 'gntr'}
a={"name":"himaja","city":"gntr","name":"yamini"}
          
a
...           
{'name': 'yamini', 'city': 'gntr'}
>>> a={"name1":"himaja","city":"gntr","name2":"yamini"}
...           
>>> a.count(1)
...           
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    a.count(1)
AttributeError: 'dict' object has no attribute 'count'
>>> a.index("city")
...           
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    a.index("city")
AttributeError: 'dict' object has no attribute 'index'
>>> a.count("name1")
...           
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a.count("name1")
AttributeError: 'dict' object has no attribute 'count'
>>> a.clear()
...           
>>> a
...           
{}
>>> b={}
...           
>>> b.update({"name":"himaja"})
...           
>>> b
...           
{'name': 'himaja'}
