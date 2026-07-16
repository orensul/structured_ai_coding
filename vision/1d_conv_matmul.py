# input tensor: (N, W, C_in)
#
# N     = batch size
#         number of images / feature maps processed together
#
# W     = spatial width of the 1D feature map
#         number of pixels/positions along the horizontal axis
#
# C_in  = number of input channels
#         number of feature maps per spatial location
#
#         Example:
#         RGB image -> C_in = 3
#         deeper CNN layer -> maybe 64 / 128 / 256 channels


# kernel tensor: (C_out, K, C_in)
#
# C_out = number of output channels / filters
#         each filter produces one output feature map
#
# K     = kernel width
#         spatial size of the filter
#
#         Example:
#         K = 3 means a 3-pixel-wide filter
#
# C_in  = number of input channels
#         filter depth must match input depth


# stride
#
# controls how far the filter moves each step
#
# stride = 1 -> slide one pixel at a time
# stride = 2 -> skip every other position


# no padding
#
# filter only applied where it fully fits inside the input
#
# output becomes smaller spatially


# no dilation
#
# filter uses consecutive pixels
# no gaps between kernel elements


# no groups
#
# every filter sees ALL input channels
#
# standard dense convolution


def conv1d(x, w, stride):
    n, c_in, w_in = x.shape
    c_out, _, w_kernel = w.shape


    out = []
    for i in range(0, w_in - w_kernel + 1, stride):
