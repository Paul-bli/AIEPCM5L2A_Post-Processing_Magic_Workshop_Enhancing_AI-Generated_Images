import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO

def generate_free_image(prompt):
    """Uses a free, public API with no key required"""
    # Using Pollinations.ai - free, no API key needed
    url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}"

    response = requests.get(url, timeout=60)
    if response.status_code == 200:
        return Image.open(BytesIO(response.content)).convert("RGB")
    else:
        raise Exception(f"API error: {response.status_code}")

def post_process_image(image):
    image = ImageEnhance.Brightness(image).enhance(1.2)
    image = ImageEnhance.Contrast(image).enhance(1.3)
    return image.filter(ImageFilter.GaussianBlur(radius=1.5))

def main():
    print("Free Image Generator - No API Key Required!")
    while True:
        prompt = input("\nEnter description (or 'exit'): ").strip()
        if prompt.lower() == 'exit':
            break
        try:
            print("Generating...")
            img = generate_free_image(prompt)
            processed = post_process_image(img)
            processed.show()

            if input("Save? (yes/no): ").lower() == 'yes':
                name = input("Filename: ").strip() or "image"
                processed.save(f"{name}.png")
                print(f"Saved as {name}.png")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()