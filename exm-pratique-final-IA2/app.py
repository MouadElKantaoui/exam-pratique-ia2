from features import features_final_list
import cv2


path= 'lena.png'


img = cv2.imread(path ,0)

list_features = features_final_list(img)
print(list_features)

