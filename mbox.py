with open("mbox-short.txt","r",encoding="utf-8") as f:
    a=f.readlines()
    z=[]
    for i in a:
        if "From " in i:
            z.append(i.split()[1])
    d={}
    for i in z:
        d[i]=d.get(i,0)+1
    print(d)

    # m=max(d.values())
    m=min(d.values())
    for i,j in d.items():
        if j==m:
            print(i,j)