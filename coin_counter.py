import cv2
import numpy as np

img = cv2.imread('/Users/nasa/Downloads/folder/OpenCv/coins.png', cv2.IMREAD_COLOR)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_blurred = cv2.blur(gray, (7,7))

detected_circles = cv2.HoughCircles(gray_blurred,
                                   cv2.HOUGH_GRADIENT, 1, 90,
                                   param1 = 100, param2 = 45,
                                   minRadius = 50, maxRadius = 70)

count = 0

if detected_circles is not None:
    detected_circles = np.uint16(np.around(detected_circles))

    for pt in detected_circles[0,:]:
        a, b, r = pt[0], pt[1], pt[2]

        cv2.circle(img, (a,b), r, (0,255,0), 2)
        cv2.circle(img, (a,b), 1, (0,0,255), 3)

        count = count + 1

cv2.putText(img, "Total coins: " + str(count), (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

cv2.imshow("Detected Coins", img)
cv2.waitKey(0)
cv2.destroyAllWindows()