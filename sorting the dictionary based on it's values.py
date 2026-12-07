a={
    "anjna":99,
    "1":68,
    "2":79,
    "5":69,

}
c={}
while a:
    b=100
    d=""
    for i,j in a.items():
        if j<b:
            b=j
            d=i
    c[d]=b
    del a[d]
    

print(c)    
