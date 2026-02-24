def alpha():
    count  =0
    def beta():
        nonlocal count
        count +=1
        print(count)
    beta()
alpha()
