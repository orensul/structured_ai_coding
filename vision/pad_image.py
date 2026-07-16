# time O(h*w) space O((h+2*pad)*(w+2*pad))
def add_padding(image, pad):
    new_h = len(image) + 2 * pad
    new_w = len(image[0]) + 2 * pad

    pad_img = [[0] * new_w for _ in range(new_h)]
    for i in range(len(image)):
        for j in range(len(image[0])):
            pad_img[i+pad][j+pad] = image[i][j]
    return pad_img



if __name__ == "__main__":
    img = []
    img.append([1,2,3])
    img.append([4,5,6])
    img.append([7,8,9])
    pad_img = add_padding(img, pad=1)
    print(pad_img)

# follow up
# generalize to 3D? N-dimensions? (the edge case of empty dimensions will likely add extra complexity that would require actual unit tests to debug)

# Answer
# for 3D We will have depth * height * width. I will create new_d = d + 2*p, new_h = h + 2*p, new_w = w + 2*p, and init the output Tensor with zeros
# When copying the original 3D, I will copy it to each dimension + pad (it will be 3 loops, for z in range(d): for i in range(h): for j in range(w)

