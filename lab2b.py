from sympy import*
x,y=symbols('x,y')
def f(x):
    return exp(x)
lhs=simplify(f(x+y))
rhs=simplify(f(x)+f(y))
print("LHS=",lhs)
print("RHS=",rhs)
if lhs==rhs:
    print("f(x) is a homomorphism")
else:
    print("f(x) is not a homomorphism")
