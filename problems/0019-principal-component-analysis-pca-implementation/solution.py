import numpy as np
## pca used to find leading direction for whole data 
def pca(data: np.ndarray, k: int) -> np.ndarray:
    mean = np.mean(data,axis = 0)
    std_dev = np.std(data,axis  = 0)
    std_safe = np.where(std_dev == 0,1.0,std_dev)
    std_data = (data - mean) / std_safe
    cov_mat = np.atleast_2d(np.cov(std_data,rowvar = False))
    eigen_val,eigen_vector = np.linalg.eigh(cov_mat)
    sorted_eig = np.argsort(eigen_val)[::-1]
    pcas = eigen_vector[:,sorted_eig[:k]].copy()
    for i in range(pcas.shape[1]):
        vec = pcas[:,i]
        signi = np.where(np.abs(vec) > 1e-10)[0]
        if signi.size > 0 and vec[signi[0]] < 0:
            pcas[:,i] = -vec
    return np.round(pcas,4)