from sympy import*
t,s=symbols('t,s',positive=True)
fn=t**3+4*t**2-6*t+8
LT=laplace_transform(fn,t,s,noconds=True)
print("given function f(t)=",fn)
print("laplace transform F(s):")
pprint(LT)
