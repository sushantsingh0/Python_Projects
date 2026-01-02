'''


We have used a python liberary like qrcode and convert url to qr


'''

import qrcode
url = input ("Type the url:- ")

img = qrcode.make(url)
type(img)  # qrcode.image.pil.PilImage
img.save("some_file.png")