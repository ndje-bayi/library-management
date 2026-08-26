import qrcode
from PIL import Image
import os

import cv2
from pyzbar import pyzbar
import numpy as np

def generate_qr_code(data, filename="qr_code.png", fill_color="black", back_color="white", size=10):
    """
    Generate a QR code from given data
    
    Args:
        data (str): Data to encode in QR code
        filename (str): Output filename
        fill_color (str): Color of QR code
        back_color (str): Background color
        size (int): Size of QR code (box size)
    """
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=size,
        border=4,
    )
    
    # Add data to QR code
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create image
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    
    # Save the image
    img.save(filename)
    print(f"QR Code saved as {filename}")
    return img

def generate_qr_with_logo(data, logo_path, filename="qr_with_logo.png"):
    """
    Generate QR code with a logo in the center
    
    Args:
        data (str): Data to encode
        logo_path (str): Path to logo image
        filename (str): Output filename
    """
    # Generate base QR code
    qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create image
    qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
    
    # Load and resize logo
    try:
        logo = Image.open(logo_path)
        logo_size = qr_img.size[0] // 4
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        
        # Calculate position to place logo
        pos = ((qr_img.size[0] - logo_size) // 2, (qr_img.size[1] - logo_size) // 2)
        
        # Paste logo on QR code
        qr_img.paste(logo, pos, logo if logo.mode == 'RGBA' else None)
        qr_img.save(filename)
        print(f"QR Code with logo saved as {filename}")
        return qr_img
    except Exception as e:
        print(f"Error adding logo: {e}")
        return None


def scan_qr_from_image(image_path):
    """
    Scan QR code from an image file
    
    Args:
        image_path (str): Path to image file
        
    Returns:
        list: List of decoded QR code data
    """
    # Read image
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Could not read image from {image_path}")
        return []
    
    # Decode QR codes
    decoded_objects = pyzbar.decode(image)
    
    results = []
    for obj in decoded_objects:
        # Extract data
        data = obj.data.decode('utf-8')
        results.append(data)
        
        # Get bounding box
        points = obj.polygon
        if len(points) > 4:
            hull = cv2.convexHull(np.array([point for point in points], dtype=np.float32))
            points = hull
        
        # Draw polygon around QR code
        n = len(points)
        for j in range(n):
            cv2.line(image, points[j], points[(j+1) % n], (0, 255, 0), 3)
        
        # Put text near QR code
        x = points[0][0]
        y = points[0][1] - 10
        cv2.putText(image, data, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        print(f"QR Code found: {data}")
    
    # Display image with detected QR codes
    if results:
        cv2.imshow("QR Code Scanner", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    return results

def scan_qr_from_webcam():
    """
    Scan QR codes using webcam in real-time
    
    Returns:
        str: Decoded data or None if interrupted
    """
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return None
    
    print("Press 'q' to quit, 's' to save image")
    
    while True:
        # Capture frame
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Decode QR codes
        decoded_objects = pyzbar.decode(frame)
        
        for obj in decoded_objects:
            data = obj.data.decode('utf-8')
            
            # Draw rectangle around QR code
            points = obj.polygon
            if len(points) > 4:
                hull = cv2.convexHull(np.array([point for point in points], dtype=np.float32))
                points = hull
            
            n = len(points)
            for j in range(n):
                cv2.line(frame, points[j], points[(j+1) % n], (0, 255, 0), 3)
            
            # Display data
            x = points[0][0]
            y = points[0][1] - 10
            cv2.putText(frame, data, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            print(f"QR Code detected: {data}")
            
            # Return data and cleanup
            cap.release()
            cv2.destroyAllWindows()
            return data
        
        # Show frame
        cv2.imshow("QR Code Scanner - Press 'q' to quit", frame)
        
        # Handle key press
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            cv2.imwrite("scanned_qr.png", frame)
            print("Image saved as scanned_qr.png")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    return None

def scan_qr_from_screenshot():
    """
    Scan QR code from screenshot using clipboard or manual selection
    (Alternative method using PIL)
    """
    from PIL import ImageGrab
    
    print("Take a screenshot of the QR code...")
    print("Press Enter when ready...")
    input()
    
    # Grab screenshot
    screenshot = ImageGrab.grab()
    
    # Convert to OpenCV format
    screenshot_cv = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    
    # Decode QR codes
    decoded_objects = pyzbar.decode(screenshot_cv)
    
    results = []
    for obj in decoded_objects:
        data = obj.data.decode('utf-8')
        results.append(data)
        print(f"QR Code found: {data}")
    
    return results

import cv2

def scan_qr_with_opencv(image_path):
    """Scan QR codes using OpenCV instead of ZBar"""
    image = cv2.imread(image_path)
    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(image)
    
    if data:
        print(f"QR Code detected: {data}")
        return data
    else:
        print("No QR code found")
        return None

# For webcam
def scan_qr_webcam_opencv():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        data, bbox, _ = detector.detectAndDecode(frame)
        
        if data:
            print(f"QR Code detected: {data}")
            # Draw rectangle
            if bbox is not None:
                for i in range(len(bbox)):
                    cv2.line(frame, tuple(bbox[i][0]), tuple(bbox[(i+1) % len(bbox)][0]), (0, 255, 0), 3)
            cv2.imshow("QR Scanner", frame)
            cap.release()
            cv2.destroyAllWindows()
            return data
        
        cv2.imshow("QR Scanner - Press 'q' to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# Example usage
if __name__ == "__main__":
    # Scan from image
    # scan_qr_from_image("qr_with_logo.png")

    scan_qr_with_opencv('qr_with_logo.png')

    # print(scan_qr_webcam_opencv())
    
    # Scan from webcam (uncomment to use)
    # scan_qr_from_webcam()
    
    # Scan from screenshot (uncomment to use)
    # scan_qr_from_screenshot()


# Example usage
# if __name__ == "__main__":
    # Simple QR code
    # generate_qr_code("https://www.example.com", "simple_qr.png")
    
    # QR code with custom colors
    # generate_qr_code("Hello, World!", "custom_qr.png", fill_color="blue", back_color="yellow")
    
    # QR code with logo (uncomment if you have a logo)
    # generate_qr_with_logo("Hello World!", "logo.png", "qr_with_logo.png")