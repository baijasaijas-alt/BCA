from sympy import*
t,s=symbols('t,s',positive=True)
fs=(s-2)/((s-2)**2+16)
ILT=inverse_laplace_transform(fs,s,t,noconds=True)
print("given function f(s)=",fs)
print("inverse laplace transform F(
