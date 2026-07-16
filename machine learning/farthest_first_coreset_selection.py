# emb       - shape (N, D)
# m         - number of points to select
# seed_idx  - starting point index
# output    - return a list of selected indices in the order they were selected

import numpy as np

def farthest_first_coreset(emb, m, seed_idx=0):
    