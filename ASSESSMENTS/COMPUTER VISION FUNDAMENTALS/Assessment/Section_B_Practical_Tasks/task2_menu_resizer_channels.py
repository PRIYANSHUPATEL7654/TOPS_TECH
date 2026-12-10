from pathlib import Path
import cv2, sys
image_path = Path(sys.argv[1]) if len(sys.argv)>1 else Path("../../assets/food_high_texture.jpg")
image = cv2.imread(str(image_path))
if image is None: raise FileNotFoundError(f"Could not load: {image_path}")
resized = cv2.resize(image, (256,256), interpolation=cv2.INTER_AREA)
blue, green, red = cv2.split(resized)
means = {"Blue":float(blue.mean()),"Green":float(green.mean()),"Red":float(red.mean())}
for channel, value in means.items(): print(f"{channel} average intensity: {value:.2f}")
dominant=max(means,key=means.get)
print(f"Highest average channel: {dominant}; this suggests {dominant.lower()} contributes most strongly to the image's average channel intensity.")
cv2.imshow("Resized Food Image",resized)
for name,channel in [("Blue",blue),("Green",green),("Red",red)]: cv2.imshow(f"{name} Channel",channel)
cv2.waitKey(0); cv2.destroyAllWindows()
