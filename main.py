import cv2
import matplotlib.pyplot as plt

image_path = 'rottweiler.jpg'
image = cv2.imread(image_path)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

height, width = image_rgb.shape[:2]

rect1_width = 50
rect1_height = 75
rect1_top_left = (50, 50)
rect1_bottom_right = (rect1_top_left[0] + rect1_width, rect1_top_left[1] + rect1_height)
cv2.rectangle(image_rgb, rect1_top_left, rect1_bottom_right, (255, 0, 0), 2)#blue

rect2_width = 50
rect2_height = 75
rect2_top_left = (50, 50)
rect2_bottom_right = (rect1_top_left[0] + rect1_width, rect1_top_left[1] + rect1_height)
cv2.rectangle(image_rgb, rect1_top_left, rect1_bottom_right, (0, 255, 0), 2)#green

center1 = (width // 2, height // 2)
radius1 = 40
cv2.circle(image_rgb, center1, radius1, (0, 0, 255), 2)#red

center2 = (width // 2+100, height // 2+100)
radius2 = 30
cv2.circle(image_rgb, center2, radius2, (0, 255, 255), 2)

font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 0.5
thickness = 1
cv2.putText(image_rgb, 'Top-Left-Triangle', (rect1_top_left[0], rect1_top_left[1] - 10), 
font, font_scale, (255, 0, 0), thickness, cv2.LINE_AA)
cv2.putText(image_rgb, 'Bottom-Right-Triangle', (rect2_bottom_right[0], rect2_bottom_right[1] - 10), 
font, font_scale, (255, 0, 0), thickness, cv2.LINE_AA)

plt.figure(figsize=(12, 8))
plt.imshow(image_rgb)
plt.axis('off')
plt.title('Annotated Image with Rectangles and Circles')
plt.show()