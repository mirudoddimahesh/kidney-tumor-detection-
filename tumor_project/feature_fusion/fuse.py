import numpy as np

def fuse_features(f1, f2):
    fused = np.concatenate((f1, f2))
    return fused
