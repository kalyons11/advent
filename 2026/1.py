with open('input_1.txt', 'r') as f:
	data = f.readlines()
	data = list(map(lambda d: int(d.strip()), data))

# find 3 most common IDs and return their product
counts = dict()
for d in data:
	counts[d] = counts.get(d, 0) + 1

top_values = sorted(counts, key=lambda c: counts[c], reverse=True)
a = top_values[0]
b = top_values[1]
c = top_values[2]
print(a * b * c)

x = top_values[-1]
y = top_values[-2]
z = top_values[-3]
print(x * y * z)
