import cv2

# Load image
img = cv2.imread('h3.webp')

# Original dimensions
height, width = img.shape[:2]

# Scale factor
scaleFactor = 1.7

# Number of scales to visualize
num_scales = 5

for i in range(num_scales):
    # Calculate new size
    new_width = int(width / (scaleFactor ** i))
    new_height = int(height / (scaleFactor ** i))
    
    # Resize image
    resized = cv2.resize(img, (new_width, new_height))
    
    # Show resized image
    cv2.imshow(f'Scale {i} (Factor: {scaleFactor**i:.2f})', resized)
    cv2.waitKey(1000)  # Wait 1 second to see each scale

cv2.destroyAllWindows()
