import json as jsn
def Y_N(msg):
    while True:
        try:
            inp=input(msg).upper()
            if inp not in ["Y","N"]:raise ValueError
            else:return(inp)
        except ValueError:
            print("<Field only accepts: Y , N>")

def reset():
    # tsk,l=int(input("enter number of tasks:")),[]
    l=[]
    with open("data.json","w") as f:
        # for i in range(tsk):
        #     l.append([input("Enter Task :"),Y_N("Done?(Y/N) :")])
        c=0
        while True:
            t=input("Enter Task :")
            if not(t.isdigit()):
                c+=1
                l.append([t,Y_N(f"{t} Done?(Y/N) :")])
            else:
                print("1. task added" if c==1 else f"{c}. tasks added\n")
                break
        jsn.dump(l,f,indent=4)

def reset_modify(l):
    # tsk,l=int(input("enter number of tasks:")),[]
    with open("data.json","w") as f:
        # for i in range(tsk):
            # l.append([input("Enter Task :"),Y_N("Done?(Y/N) :")])
        jsn.dump(l,f,indent=4)

def retrieve_data():
    try:
        with open("data.json","r") as f:
            l=jsn.load(f)
    except jsn.decoder.JSONDecodeError:
        print("No Past data , creating a new one")
        reset()
    for k in l:
        i=k[0]
        j=k[1]
        if j=="N":
            print(f"-[ ]{i}")
        else:
            print(f"-[x]{i}")
    return l
def retrieve_return_data():
    with open("data.json","r") as f:
        l=jsn.load(f)
    # for k in l:
    #     i=k[0]
    #     j=k[1]
    #     if j=="N":
    #         print(f"-[ ]{i}")
    #     else:
    #         print(f"-[x]{i}")
    return l

def edit():
    with open("data.json","r") as f:
        l=jsn.load(f)

    for n,k in enumerate(l):
        i=k[0]
        j=k[1]
        if j=="N":
            print(f"<{n}> -[ ]{i}")
        else:
            print(f"<{n}> -[x]{i}")
    sd=input("enter commas seperated values to update: ").replace(" ","").split(",")
    nd=[int(i) for i in sd]
    for n,k in enumerate(l):
        i=k[0]
        j=k[1]
        if n in nd:
            ch=Y_N(f"Enter The change to be made (Y/N) in task:{i}:")
            k[1]=ch
    # print(l)pass
    reset_modify(l)
    retrieve_data()

def add_task():
    # tsk,l=int(input("enter number of tasks:")),[]
    l=[]
    # for i in range(tsk):
    #     l.append([input("Enter Task :"),Y_N("Done?(Y/N) :")])
    # d=retrieve_return_data()
    # d.extend(l)
    # reset_modify(d)
    c=0
    while True:
        t=input("Enter Task :")
        if not(t.isdigit()):
            c+=1
            l.append([t,Y_N(f"{t} Done?(Y/N) :")])
        else:
            print()
            print("1 task added" if c==1 else f"{c} tasks added\n")
            break
    d=retrieve_return_data()
    d.extend(l)
    reset_modify(d)
    # print(d)

print("""
------------TODO------------
    1)Create New
    2)Add Task
    3)View Todo
    4)Change Task Status
    5)Exit
""")
while True:
    while True:
        UI=input("Select:").strip()
        try:
            UI=int(UI)
            if UI in [1,2,3,4,5]:
                break
            else:
                print("Enter number from: 1 , 2 , 3 , 4 , 5")
        except ValueError:
            print("Enter a number")
    if UI==1:reset()
    elif UI==2:add_task()
    elif UI==3:retrieve_data()
    elif UI==4:edit()
    elif UI==5:break