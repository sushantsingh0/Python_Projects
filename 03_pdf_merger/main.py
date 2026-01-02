'''

==================== This is a pdf merger app using pydf2 liberary ========================

Install in terminal using = "pip install PyPDF2"


'''

from PyPDF2 import PdfWriter

merger = PdfWriter()

pdfs= []
a= int (input ("Enter number of pdfs:- "))

for i in range (0, a):
    name = input ("Enter the name of pdfs:- ")
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()
