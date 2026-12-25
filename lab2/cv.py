import cv2
import numpy as np

img1 = cv2.imread("cat1.jpg")
img2 = cv2.imread("cat2.jpg")
img3 = cv2.imread("cat3.jpg")
img4 = cv2.imread("cat4.jpg")

target_size = (500, 500)
img1 = cv2.resize(img1, target_size)
img2 = cv2.resize(img2, target_size)
img3 = cv2.resize(img3, target_size)
img4 = cv2.resize(img4, target_size)

top_row = np.hstack((img1, img2))
bottom_row = np.hstack((img3, img4))
collage = np.vstack((top_row, bottom_row))

cv2.imwrite("cat_collage.jpg", collage)
