import cv2
import numpy as np
from config import IMG_SIZE


def preprocess_image(image):
    if image is None:
        return None
    blur = cv2.GaussianBlur(image, (5, 5), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)
    return hsv


def segment_apple(hsv):
    if hsv is None:
        return []
    
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])
    
    lower_green = np.array([35, 100, 100])
    upper_green = np.array([85, 255, 255])
    
    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([35, 255, 255])
    
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask_red = mask1 + mask2
    mask_green = cv2.inRange(hsv, lower_green, upper_green)
    mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)
    
    mask = mask_red + mask_green + mask_yellow
    
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return contours


def extract_features(image, contours):
    if not contours or image is None:
        return None
    
    largest_contour = max(contours, key=cv2.contourArea)
    area = cv2.contourArea(largest_contour)
    
    if area < 1000:
        return None
    
    perimeter = cv2.arcLength(largest_contour, True)
    x, y, w, h = cv2.boundingRect(largest_contour)
    
    apple_roi = image[y:y+h, x:x+w]
    if apple_roi.size == 0:
        return None
    
    hsv_roi = cv2.cvtColor(apple_roi, cv2.COLOR_BGR2HSV)
    
    h_mean = np.mean(hsv_roi[:, :, 0])
    s_mean = np.mean(hsv_roi[:, :, 1])
    v_mean = np.mean(hsv_roi[:, :, 2])
    
    h_std = np.std(hsv_roi[:, :, 0])
    s_std = np.std(hsv_roi[:, :, 1])
    v_std = np.std(hsv_roi[:, :, 2])
    
    aspect_ratio = w / h if h > 0 else 0
    circularity = 4 * np.pi * area / (perimeter ** 2) if perimeter > 0 else 0
    
    red_ratio = calculate_color_ratio(hsv_roi, 'red')
    green_ratio = calculate_color_ratio(hsv_roi, 'green')
    yellow_ratio = calculate_color_ratio(hsv_roi, 'yellow')
    
    return {
        'area': area,
        'perimeter': perimeter,
        'width': w,
        'height': h,
        'h_mean': h_mean,
        's_mean': s_mean,
        'v_mean': v_mean,
        'h_std': h_std,
        's_std': s_std,
        'v_std': v_std,
        'aspect_ratio': aspect_ratio,
        'circularity': circularity,
        'red_ratio': red_ratio,
        'green_ratio': green_ratio,
        'yellow_ratio': yellow_ratio
    }


def calculate_color_ratio(hsv_roi, color_type):
    if hsv_roi is None or hsv_roi.size == 0:
        return 0
    
    total_pixels = hsv_roi.shape[0] * hsv_roi.shape[1]
    
    if color_type == 'red':
        lower1 = np.array([0, 100, 100])
        upper1 = np.array([10, 255, 255])
        lower2 = np.array([160, 100, 100])
        upper2 = np.array([180, 255, 255])
        mask1 = cv2.inRange(hsv_roi, lower1, upper1)
        mask2 = cv2.inRange(hsv_roi, lower2, upper2)
        mask = mask1 + mask2
    elif color_type == 'green':
        lower = np.array([35, 100, 100])
        upper = np.array([85, 255, 255])
        mask = cv2.inRange(hsv_roi, lower, upper)
    elif color_type == 'yellow':
        lower = np.array([20, 100, 100])
        upper = np.array([35, 255, 255])
        mask = cv2.inRange(hsv_roi, lower, upper)
    else:
        return 0
    
    color_pixels = cv2.countNonZero(mask)
    return color_pixels / total_pixels if total_pixels > 0 else 0


def detect_defects(image, contours):
    if not contours or image is None:
        return {'defect_count': 0, 'defect_area': 0}
    
    largest_contour = max(contours, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(largest_contour)
    
    apple_roi = image[y:y+h, x:x+w]
    if apple_roi.size == 0:
        return {'defect_count': 0, 'defect_area': 0}
    
    gray = cv2.cvtColor(apple_roi, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    edges = cv2.Canny(blurred, 50, 150)
    
    kernel = np.ones((3, 3), np.uint8)
    edges = cv2.dilate(edges, kernel, iterations=1)
    
    defect_contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    defect_count = 0
    defect_area = 0
    apple_area = w * h
    
    for contour in defect_contours:
        area = cv2.contourArea(contour)
        if 100 < area < apple_area * 0.1:
            defect_count += 1
            defect_area += area
    
    return {
        'defect_count': defect_count,
        'defect_area': defect_area,
        'defect_ratio': defect_area / apple_area if apple_area > 0 else 0
    }


def prepare_image_for_model(image, target_size=IMG_SIZE):
    if image is None:
        return None
    
    img = cv2.resize(image, target_size)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = img.astype('float32') / 255.0
    return img
