from pathlib import Path
import cv2, sys
image_path = Path(sys.argv[1]) if len(sys.argv)>1 else Path("../../assets/food_high_texture.jpg")
image = cv2.imread(str(image_path))
if image is None:
    print(f"ERROR: Could not load image: {image_path}")
    raise SystemExit(1)
height, width = image.shape[:2]
channels = 1 if image.ndim == 2 else image.shape[2]
print(f"Height: {height}, Width: {width}, Channels: {channels}")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Original Food Image", image)
cv2.imshow("Grayscale Food Image", gray)
saved = Path("grayscale_food.jpg")
if not cv2.imwrite(str(saved), gray):
    raise OSError(f"Could not save {saved}")
print(f"Saved grayscale image: {saved}")
cv2.waitKey(0)
cv2.destroyAllWindows()
