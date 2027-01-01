import numpy as np
rows = int(input("Enter the no. of rows: "))
col = int(input("Enter the no. of columns: "))
x = []
for i in range(rows):
    p = []
    for j in range(col):
        val = int(input(f"Enter the element of A at [{i+1}][{j+1}]:"))
        p.append(val)
    x.append(p)
b = []
for l in range(rows):
    value2 = int(input(f"Enter element B at [{l+1}][1]: "))
    b.append([value2])
a = np.array(x, dtype="float16")
b = np.array(b, dtype="float16")
print(a.shape, b.shape)
aug = np.hstack((a, b))
print(aug)
def convertmatrix(aug):
    N, M = aug.shape
    max_element = max(aug[:, 0])
    maxindex = np.where(aug[:, 0] == max_element)[0]

    if maxindex[0] != 0:
        aug[[0, maxindex[0]], :] = aug[[maxindex[0], 0], :]

    for i in range(1, N):

        if aug[i, i] == 0:
            print("matrix is singular")
            return None

        else:
            aug[i] = aug[i] / aug[i, i]

        for j in range(N):
            if i != j:
                aug[j] = aug[j] - aug[i] * aug[j, i]

    return aug
    print(convertmatrix(aug))
x = a.astype("int")
y = b.astype("int")
print(x.dtype, y.dtype)
print(np.linalg.solve(x, y))



'''Enter the no. of rows: 2
Enter the no. of columns: 2
Enter the element of A at [1][1]:1
Enter the element of A at [1][2]:2
Enter the element of A at [2][1]:3
Enter the element of A at [2][2]:4
Enter element B at [1][1]: 1
Enter element B at [2][1]: 2
(2, 2) (2, 1)
[[1. 2. 1.]
 [3. 4. 2.]]
int64 int64
[[0. ]
 [0.5]]'''