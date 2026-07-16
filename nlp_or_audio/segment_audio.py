
def segment_audio(energy, threshold=0.0):
    segments = []
    start = None

    for i, val in enumerate(energy):
        if val > threshold and start is None:
            start = i
        elif val <= threshold and start:
            segments.append((start, i-1))
            start = None

    if start:
        segments.append((start, len(energy)-1))

    return segments

import numpy as np


# O(n) time and space

def segment_audio_np(energy, threshold=0):
    # True where audio is active
    active = np.array(energy) > threshold
    active_int = active.astype(int)

    transitions = np.diff(active_int)
    segment_starts = np.where(transitions == 1)[0] + 1
    segment_ends = np.where(transitions == -1)[0]

    if active[0]:
        segment_starts = np.insert(segment_starts, 0, 0)
    if active[-1]:
        segment_ends = np.insert(segment_ends, len(active) - 1)

    return list(zip(segment_starts, segment_ends))


energy = [0, 0, 3, 4, 0, 0, 5, 6, 0]
print(segment_audio_np(energy))
