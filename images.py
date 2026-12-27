from PIL import Image, ImageFilter

img = Image.open('./Pokedex/005 pikachu.jpg')
filtered_img = img.filter(ImageFilter.BLUR)
filtered_img.save("blur.png", 'png')