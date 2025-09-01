lst = [1, 5, 4, 8, 6, 1, 5, 3, 3, 2, 4]
num_counter = []
for i in lst:
    if i not in num_counter:
        num_counter.append(i)
    else:
        continue
print(num_counter)