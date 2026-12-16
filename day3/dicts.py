marks = {"maths": 80, "physics": 70, "python": 90}
print(marks["physics"])
marks["python"] = 95
marks ["english"] = 85

for a in marks:
    print (a, marks[a])

total = 0
for a in marks:
    total = total + marks[a]

print (total)
