import numpy as np

a = np.array([[1,2,3],[4,5,6]])
print("a =", a)
print("shape =", a.shape)
print("ndim =", a.ndim)
print("dtype =", a.dtype)
print("1=",a[0,0]," 2=",a[0,1]," 4=",a[1,0])
print("row 1 =",a[0,:]," and row 2=", a[1,:])
print("2,3=",a[0,1:], "4,5=", a[1,:2])

print("\nTEST 1 PASSED, array\n")

b = np.array([[200,2134,431],[2345,1324,234]])
mask = b>2000
print("boolean filtering", mask,"Actual values", b[mask])
b[b>1000] = 1
print("applying condition b>1000, then change to 1=", b)

print("\nTEST 2 PASSES, masking\n")
