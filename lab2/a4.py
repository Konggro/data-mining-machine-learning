a = ["Bat", "Bold", "Naraa", "Bolor"]


b = a.copy()
b[0] = "Changed"
print("a:", a)   
print("b:", b)   


c = a
c[0] = "AlsoChanged"
print("a:", a)   
print("c:", c)   

