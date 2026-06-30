#Importing and reading image
import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("/Users/atharva.gautam.29/Desktop/After class projects 1/Project_62_Image_Manipulation/original_image/tilted_image.webp")
# Converting image to grayscale and showing it
grayscale = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(grayscale,cmap='gray')
plt.title("Grayscale Image")
plt.show()
cv2.imwrite("Grayscale_Image.jpg",grayscale)

# Cropping the image and showing it (Random Crop)
cropped_image = image[200:500,500:700]
cropped_rgb = cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped Image")
plt.show()
cv2.imwrite("Cropped_Image.jpg",cropped_rgb)

# Rotating Image 45 degrees
(h, w) = image.shape[:2]
center = (w//2, h//2)
a = cv2.getRotationMatrix2D(center, 45, 1.0) 
rotated_image = cv2.warpAffine(image,a,(w,h))
rotated_rgb = cv2.cvtColor(rotated_image,cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Roatated Image")
plt.show()
cv2.imwrite("Rotated_Image.jpg",rotated_rgb)

#Did not learn how to brighten an image yet

