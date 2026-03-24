G=list(range(9))
H={0,3,6}
print("G =",G)
print("H =",H)
for g in G:
    H1={(g + h - g)% 9 for h in H}
    if H1!=H:
        print("H not normal")
        break
    else:
        print("H is a normal subgroup of G")
