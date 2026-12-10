from pathlib import Path
import argparse
import cv2
import numpy as np

def main():
    parser=argparse.ArgumentParser(description="Food image edge analysis")
    parser.add_argument("image",nargs="?",default="../../assets/food_high_texture.jpg",help="Path to input food image")
    parser.add_argument("--low",type=int,default=100,help="Canny low threshold")
    parser.add_argument("--high",type=int,default=200,help="Canny high threshold")
    args=parser.parse_args()
    if not (0 <= args.low < args.high <= 255):
        parser.error("Thresholds must satisfy 0 <= low < high <= 255.")
    image=cv2.imread(args.image)
    if image is None:
        raise SystemExit(f"ERROR: image could not be read: {args.image}")
    resized=cv2.resize(image,(300,300),interpolation=cv2.INTER_AREA)
    gray=cv2.cvtColor(resized,cv2.COLOR_BGR2GRAY)
    blurred=cv2.GaussianBlur(gray,(5,5),0)
    edges=cv2.Canny(blurred,args.low,args.high)
    edge_pixels=cv2.countNonZero(edges)
    # hconcat requires equal height and channel count; convert edge map to BGR.
    edge_bgr=cv2.cvtColor(edges,cv2.COLOR_GRAY2BGR)
    combined=cv2.hconcat([resized,edge_bgr])
    output=Path("ai_edge_output.jpg")
    if not cv2.imwrite(str(output),edges):
        raise OSError(f"Could not save output: {output.resolve()}")
    cv2.imshow("Original Food Image | Canny Edge Map",combined)
    print(f"Total edge pixels: {edge_pixels}; saved {output.resolve()}")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__=="__main__":
    main()
