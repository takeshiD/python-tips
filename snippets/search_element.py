import time
def example_set(N: int) -> float:
    a = set()
    for i in range(N):
        a.add(f"example{i}")
    start = time.time()
    if f"example{N-1}" in a:
        print("Found!")
    else:
        print("Not Found")
    ellapse = time.time() - start
    return ellapse

def example_list(N: int) -> float:
    a = list()
    for i in range(100000):
        a.append(f"example{i}")
    start = time.time()
    if f"example{N-1}" in a:
        print("Found!")
    else:
        print("Not Found")
    ellapse = time.time() - start
    return ellapse

if __name__ == "__main__":
    N = 1000000
    print("List: {}sec".format(example_list(N)))
    print("Set:  {}sec".format(example_set(N)))
    print("List/Set = {}".format(example_list(N)/example_set(N)))
