import cv2

img = cv2.imread("food.jpg")
resized = cv2.resize(img, (300, 300))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, 100, 200)
edge_pixels = cv2.countNonZero(edges)

combined = cv2.hconcat([resized, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)])
cv2.imshow("Original and Edges", combined)
cv2.imwrite("ai_edge_output.jpg", edges)
print("Edge pixels:", edge_pixels, "Saved: ai_edge_output.jpg")
cv2.waitKey(0)
cv2.destroyAllWindows()
