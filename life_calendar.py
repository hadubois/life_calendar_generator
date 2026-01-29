# import canvas class from pdfgen of reportlab
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

width, height = A4
square_nb = 52
line_nb = 90
top_margin = 42
side_margin = 10
gap = 2
square_width = (height - (1.5 * top_margin) - ((line_nb - 1) * gap)) / line_nb
square_line_width = square_nb * square_width + (square_nb - 1) * gap
font_size = 6

# define the draw_title funcition on c object
def draw_title(c):
    c.drawCentredString(width/2, height - (top_margin / 2),"Life Calendar")
def set_textsize(c):
    c.setFont("Times-Roman", font_size)

# header
c = canvas.Canvas("life_calendar.pdf")
draw_title(c)

# draw the week counter
set_textsize(c)
x = (width - square_line_width) / 2
y = height - top_margin + font_size + gap
for i in range (0, square_nb):
    c.drawString(x, y, str(i + 1))
    x += square_width + gap

# draw lines
y = height - top_margin
for i in range (0, line_nb):
    x = (width - square_line_width) / 2
    c.drawString(x - font_size - gap, y + gap/2, str(i + 1))
    for j in range (0, square_nb):
        c.rect(x, y, square_width, square_width)
        x += square_width + gap
    y -= square_width + gap

# finish the current page and create the pdf file
c.showPage()
c.save()