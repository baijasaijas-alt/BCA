Z2=[0,1]
G=[1,-1]
f=lambda x:(-1)**x
one_one=len(set(f(x) for x in  Z2)) == len(Z2)
onto=set(f(x) for x in Z2) == set(G)
if one_one and onto:
    print("f is an isomorphism")
else:
     print("f is NOT an isomorphism")
