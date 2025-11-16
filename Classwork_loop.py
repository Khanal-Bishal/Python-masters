for prefix in range(2, 10):
    for suffix in range(1, prefix+1):
        print(f"{suffix} * {prefix} = {prefix * suffix}", end=" ")
    print(" ")
