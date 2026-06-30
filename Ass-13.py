import threading

pattern = "Python"

def search(lines, start, end):

    for i in range(start, end):

        if pattern in lines[i]:
            print(f"Found in line {i+1}")

with open("largefile.txt") as f:
    lines = f.readlines()

size = len(lines)

mid = size // 2

t1 = threading.Thread(target=search, args=(lines, 0, mid))
t2 = threading.Thread(target=search, args=(lines, mid, size))

t1.start()
t2.start()

t1.join()
t2.join()