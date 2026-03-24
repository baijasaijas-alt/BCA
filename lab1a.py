G={1,-1,1j,-1j}
H={1,-1}
print("G =",G)
print("H =",H)
for g in G:
    H1={g*h*(g**-1)for h in H}
    if H1!=H:
        print("H is not a normal subgroup of G")
        break
    else:
        print("H is a normal subgroup of G")
