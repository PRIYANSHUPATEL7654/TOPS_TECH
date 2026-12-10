from pathlib import Path
import cv2, sys
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path("../../assets/packaging_label.jpg")
img=cv2.imread(str(path))
if img is None: raise FileNotFoundError(f"Could not load: {path}")
h,w=img.shape[:2]
M=cv2.getRotationMatrix2D((w/2,h/2),-90,1) # -90 degrees = 90 degrees clockwise
rotated=cv2.warpAffine(img,M,(w,h))
cv2.imshow("Rotated",rotated)
rh,rw=rotated.shape[:2]
crop=rotated[rh//2:rh,rw//2:rw]
if crop.size==0: raise ValueError("The lower-right crop is empty.")
cv2.imshow("Lower-right crop",crop)
flipped=cv2.flip(crop,1); cv2.imshow("Flipped crop",flipped)
blur=cv2.GaussianBlur(flipped,(5,5),0)
edges=cv2.Canny(blur,50,150)
cv2.imshow("Label Edges",edges)
if not cv2.imwrite("label_edges.jpg",edges): raise OSError("Could not save label_edges.jpg")
print("Saved label_edges.jpg")
cv2.waitKey(0); cv2.destroyAllWindows()
