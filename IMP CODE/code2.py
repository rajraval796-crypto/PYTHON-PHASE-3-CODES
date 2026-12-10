with open("scores.txt",encoding="utf-8") as f:
    a=f.readlines()
    # li=[]
    # for i in a:
    #     if int(i.split()[2])>int(i.split()[-1]):
    #         li.append(i.split()[1])
    #     else:
    #         li.append(i.split()[3])
    
    # d={}
    # for i in li:
    #     d[i]=d.get(i,0)+1
    # m=max(d.values())
    # for i,j in d.items():
    #     if j==m:
    #         print(i,j)
    
#------------------------------------------ average ----------------------------------
#     avg=[]
#     for i in a:
#         avg.append(float((i.split())[2]))
#         avg.append(float((i.split())[-1]))
#     print(f"THE AVERAGE IS {sum(avg)/len(avg)}")

#----------------------------------- max--------------------- 

