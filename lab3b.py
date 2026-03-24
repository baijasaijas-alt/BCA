Z6=[0,1,2,3,4,5]
Z2=[0,1]
def f(x):
   return x % 2                                                                                                                                                                                                                       
one_one=len(set(f(x) for x in  Z6)) == len(Z6)
onto=set(f(x) for x in Z6) == set(Z2)
if one_one and onto:
    print("f is an isomorphism")
else:
     print("f is NOT an isomorphism")

