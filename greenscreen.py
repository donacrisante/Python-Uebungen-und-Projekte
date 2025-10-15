from PIL import Image

BACKGROUND_FILE = 'landschaft_wallis.jpeg'
PERSON_FILE = 'dona_fischbachau.jpg'
F = 0.9
im_background = Image.open(BACKGROUND_FILE)
im_person = Image.open(PERSON_FILE)
list_person = list(im_person.getdata())
list_mask = [0 if g > F * (r + b) else 255
             for r, g, b in list_person]
im_mask = Image.new(mode = 'L', size = im_person.size)
im_mask.putdata(list_mask)
im_background.paste(im_person, box = (100, 10), mask = im_mask)
im_background.show()
