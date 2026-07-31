a = {
    'a':1,
    'b':2,
    'c':3, }
a['a'] = 2
a['d'] = 4
a['e'] = a
a['f'] = 5
del a['b']
for c in a:

    print(c,a[c])
b = [1,2,30]
print(b)