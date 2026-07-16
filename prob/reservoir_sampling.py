import random


def selectKItems(stream, n, k):
    reservoir = [0] * k
    for i in range(k):
        reservoir[i] = stream[i]
    i = 0
    while i < n:
        j = random.randrange(i+1)
        if j < k:
            reservoir[j] = stream[i]
        i += 1
    return reservoir

if __name__ == "__main__":
    stream = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
    r = selectKItems(stream, len(stream), k=5)
    print(r)