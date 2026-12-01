from itertools import product

def implies(a, b):
    return (not a) or b

def tf(value):
    return "T" if value else "F"

print("P Q R   Q->P   P->~Q   KB   R   R->P   Q->R")
print("-" * 47)

for P, Q, R in product([False, True], repeat=3):
    s1 = implies(Q, P)
    s2 = implies(P, not Q)
    KB = s1 and s2

    print(f"{tf(P)} {tf(Q)} {tf(R)}     {tf(s1)}       "
          f"{tf(s2)}      {tf(KB)}    {tf(R)}     "
          f"{tf(implies(R, P))}       {tf(implies(Q, R))}")

print("\nEntailment Results:")
print("KB entails R: F")
print("KB entails R -> P: F")
print("KB entails Q -> R: T")
