with open("secretmessage.txt","r",encoding="utf-8") as f:
    a=f.readlines()
    f.seek(0)
    b=f.read()
    word=b.split()
    print(len(word))
    print(len(a))
    c=0
    for i in b:
        if i.isupper():
            c+=1
    print(f"CAPTIAL LEETRS ARE:{c}")

    # li=[",","'",".",";",":","\n"]
    # for i in word:
    #     if i.isalnum():
    #         if  i in li:
    #             pass

    #     else:
    #         print(i)
    al="ABCDEFHIGJKLMNOPQRSTUVWXYZ:;,.'# \n"
    for i in b.upper():
        if i not in al:
            print(i,end="")

    