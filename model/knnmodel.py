# import pickle
# from sklearn.neighbors import NearestNeighbors
# import streamlit as st
# import numpy as np



# filenames = pickle.load(open("model/filenames1.pkl","rb"))


# features = np.load("model/features1.npy")
# # filenames = pickle.load(open("model/filenames.pkl", "rb"))

# neighbors = NearestNeighbors(n_neighbors=6, algorithm='brute', metric='euclidean')
# neighbors.fit(features)

# def get_neighbors(query_features):
#     dist, indices = neighbors.kneighbors([query_features])
#     return indices[0], filenames


import numpy as np
import pickle
import streamlit as st
from sklearn.neighbors import NearestNeighbors

@st.cache_resource
def load_knn():
    features = np.load("model/features1.npy").astype("float32")

    with open("model/filenames1.pkl", "rb") as f:
        filenames = pickle.load(f)

    knn = NearestNeighbors(
        n_neighbors=6,
        algorithm="brute",
        metric="euclidean"
    )

    knn.fit(features)

    return knn, filenames

def get_neighbors(feature):
    knn, filenames = load_knn()

    distances, indices = knn.kneighbors(
        np.array(feature, dtype="float32").reshape(1, -1)
    )

    return indices[0][1:], filenames
