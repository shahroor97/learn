import numpy as np

a = np.array([[1,2,3], [5,6,7]])
print("ARRAY OBJECTS\n")
print("a =", a)
print("shape =", a.shape)
print("ndim =", a.ndim)
print("dtype =", a.dtype)

print("\nARRAY MANIPULATION\n")
print("First Row/Dim, All Columns:", a[0])
print("First Row/Dim, First Column :", a[0,0])
print("All Row/Dim, Second Column:", a[:,1])
print("Second Row/Dim, All Columns:", a[1,:])

print("Ok now we'll add ", a[0,:], " and", a[1,:], "which =", a[0,:]+a[1,:])
print("\nBROADCASTING\n")
print("Add 10 to each column in", a[0,:], "which =", a[0, :]+10, "by doing this : a[0, :] + 10")

b = np.array([[1,2,3], [4,5,6]])
print("\nMASK\n")
mask = b>3
print("Mask 1 is value>3")
print("mask = Printing boolean values meeting mask conditions=\n", mask)
print("a[mask] = Printing the values meeting mask conditions = ", b[mask])

c = np.array([[2,3,4], [5,6,7]])

c[c>3] = 99
print("Mask 2 is value>3 then change to 99")
[print("c[c>3] = applying mask to array \"c\"",c)]