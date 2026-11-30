with open("namelist.txt", "r") as f:
    names = f.readlines()
    # print(f"NUMBER OF LINES IN THE LIST IS: {len(names)}")
    f.seek(0)
    y=f.read()
    z=y.split()
    # print(f"NUMBER OF WORDS IN THE LIST IS: {len(z)}")
    a=[]
    for i in names:
        if "a" in i:
            a.append(i)
    # print(f"THE NUMBER OF LINES WITH LETTER A IS: {len(a)}")
    u=0
    l=0
    for i in y:
        if i.isupper():
            u+=1
        elif i.islower():
            l+=1
# print(f"THE NUMBER OF UPPER CASE LETTERS IS:{u}")
# print(f"THE NUMBER OF LOWER CASE LETTERS IS: {l}") 

for i in names:
    print(i[::-1])

dot=0
for i in names:
    if "." in i:
        print(i.upper())
        dot+=1
# print(f"THE NUMBER OF LINES WITH A DOT IS: {dot}")
for i in names:
    r=i.split()[-1]
    print(r[0].upper() + r[1:-1]+r[-1].upper())