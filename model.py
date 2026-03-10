import math
Data=[1,3,5]
def produit(T):
S=1
for t in T:
S*=t
return S 
Prod_math=math.prod(Data)
Prod_fonction=produit(Data)
print('le produit avec math est : ', Prod_math)
print('le produit avec fonction est : ', Prod_fonction)
print('le min est :', min(Data))
^print('le max est :', max(Data))

