
# Assume input tensors
# query: (B, T, D)
# key:   (B, T, D)
# value: (B, T, D)
# where B is batch size, T is sequence length, and D is embedding dimension.

# The idea is:
# Project input into Q, K, V.
# Split embedding dimension into multiple heads.
# Compute scaled dot-product attention per head.
# Concatenate heads back.
# Apply a final linear projection.

import torch
import torch.nn as nn
import torch.nn.functional as F
import math

class MultiHeadAttention(torch.nn.Module):
    def __init__(self, embed_size, num_heads):
        self.embed_size = embed_size
        self.num_heads = num_heads
        if embed_size % num_heads != 0:
            raise ValueError("embed_dim must be divisible by num_heads")
        self.head_dim = embed_size // num_heads

        self.query_weights = torch.randn(embed_size, embed_size)
        self.key_weights = torch.randn(embed_size, embed_size)
        self.value_weights = torch.randn(embed_size, embed_size)
        self.out = torch.randn(embed_size, embed_size)

    def scaled_dot_product_attention(self, Q, K, V, mask=None):

