from PIL import Image
img = Image.new("L", (100, 100))
print(img.size)
print(type(img))          # <class 'PIL.Image.Image'>
img_resized = img.resize((28, 28))
print(img_resized.size)   # (28, 28)
