import numpy as np
import cv2
from skimage.feature import graycomatrix , graycoprops , local_binary_pattern
from BiT import bio_taxo



def glcm_features(array):

    return glcm_final_list


def lbp_features(array):
    
    return lbp_final_list  
  
    
def bitdesc_features(array):

    return bitdesc_final_list


def features_final_list(array):
    return bitdesc_features(array) + lbp_features(array) + glcm_features(array)