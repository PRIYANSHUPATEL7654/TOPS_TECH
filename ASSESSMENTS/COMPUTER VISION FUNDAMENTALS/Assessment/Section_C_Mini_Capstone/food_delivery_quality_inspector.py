from pathlib import Path
import cv2
import numpy as np

def load_image(path):
    image=cv2.imread(str(path))
    if image is None: raise FileNotFoundError(f"Could not load image: {path}")
    return image

def inspect(path):
    image=load_image(path)
    h,w=image.shape[:2]
    channels=1 if image.ndim==2 else image.shape[2]
    print(f"Image: {path} | width={w}, height={h}, channels={channels}")
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    gray_name=Path(path).stem+"_gray.jpg"
    cv2.imwrite(str(gray_name),gray)
    print("Saved grayscale:",gray_name)
    resized=cv2.resize(image,(256,256),interpolation=cv2.INTER_AREA)
    b,g,r=cv2.split(resized)
    means={"B":float(b.mean()),"G":float(g.mean()),"R":float(r.mean())}
    print("Channel means:",{k:round(v,2) for k,v in means.items()})
    dominant=max(means,key=means.get)
    print("Dominant average channel:",dominant)
    return image,gray

def transform(image,angle):
    h,w=image.shape[:2]
    matrix=cv2.getRotationMatrix2D((w/2,h/2),angle,1)
    rotated=cv2.warpAffine(image,matrix,(w,h))
    rh,rw=rotated.shape[:2]
    crop_h,crop_w=int(rh*.60),int(rw*.60)
    y1=(rh-crop_h)//2; x1=(rw-crop_w)//2
    cropped=rotated[y1:y1+crop_h,x1:x1+crop_w]
    flipped=cv2.flip(cropped,1)
    cv2.imshow("1 - Rotated",rotated); cv2.imshow("2 - Central 60% crop",cropped); cv2.imshow("3 - Horizontal flip",flipped)
    cv2.waitKey(0); cv2.destroyAllWindows()
    return flipped

def edge_scan(image):
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    blurred=cv2.GaussianBlur(gray,(5,5),0)
    edges=cv2.Canny(blurred,100,200)
    count=cv2.countNonZero(edges)
    verdict="High texture (good detail)" if count>5000 else "Low texture (may need re-shoot)"
    print(f"Edge pixels: {count} — {verdict}")
    cv2.imshow("Edge-based Quality Scan",edges); cv2.waitKey(0); cv2.destroyAllWindows()
    return edges,count,verdict

def main():
    current=None
    while True:
        print("\\nFOOD DELIVERY IMAGE QUALITY INSPECTOR")
        print("1. Load & inspect image\\n2. Resize and analyse colour channels\\n3. Apply transformation pipeline\\n4. Run edge-based quality scan\\n5. Exit")
        choice=input("Select option: ").strip()
        if choice=="5": print("Exiting."); break
        if choice not in {"1","2","3","4"}: print("Invalid option."); continue
        if choice=="1":
            path=input("Image path: ").strip()
            try: current,_=inspect(path)
            except (FileNotFoundError,cv2.error) as exc: print("Error:",exc)
        elif current is None:
            print("Load an image first using option 1.")
        elif choice=="2":
            resized=cv2.resize(current,(256,256),interpolation=cv2.INTER_AREA)
            b,g,r=cv2.split(resized)
            for name,ch in [("B",b),("G",g),("R",r)]: print(f"{name} mean: {ch.mean():.2f}"); cv2.imshow(f"{name} channel",ch)
            cv2.imshow("Resized image",resized); cv2.waitKey(0); cv2.destroyAllWindows()
        elif choice=="3":
            try: angle=float(input("Rotation angle in degrees: "))
            except ValueError: print("Enter a valid numeric angle."); continue
            transform(current,angle)
        elif choice=="4": edge_scan(current)

if __name__=="__main__": main()
