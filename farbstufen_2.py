from PIL import Image

FILE = 'dona_indien.png'
im = Image.open(FILE)
list_im = list(im.getdata())
list_new_im = [(200, 0, 0) if sum(pixel) < 350
               else (200, 200, 255)
               for pixel in list_im]
new_im = Image.new(mode=im.mode, size=im.size)
new_im.putdata(list_new_im)
new_im.show()
                
