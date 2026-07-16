
# x = [1, 2, 3, 4, 5]
# w = [1, 0, -1]

# 1*1 + 2*0 + 3*-1 = -2
# 2*1 + 3*0 + 4*-1 = -2
# 3*1 + 4*0 + 5*-1 = -2

def conv_1d(x, w):
    output = []
    for i in range(len(x) - len(w) + 1):
        dot_p_result = 0
        for j in range(len(w)):
            dot_p_result += x[i+j] * w[j]
        output.append(dot_p_result)
    return output

if __name__ == "__main__":
    x = [1, 2, 3, 4, 5]
    w = [1, 0, -1]
    print(conv_1d(x, w))