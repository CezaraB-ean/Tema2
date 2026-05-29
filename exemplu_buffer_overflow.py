MAX = 10
vector = []

n = int(input("Cate valori doriti sa introduceti? "))

for i in range(n):
    valoare = int(input(f"Elementul {i + 1}: "))

    if i < MAX:
        vector.append(valoare)
    else:
        print("Buffer Overflow! Elementul", valoare, "nu a mai fost salvat.")

print("Elementele salvate sunt:", vector)