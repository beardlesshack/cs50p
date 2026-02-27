from fpdf import FPDF


name = input("Name: ")

pdf = FPDF()#orientation="P", unit="mm", format="A4")
pdf.add_page()

# place header "CS50 Shirtificate"
pdf.set_font("helvetica", "B", 45)
pdf.cell(0, 60, "CS50 Shirtificate", align="C")

# Get shirt image
pdf.image("myshirt.png", x=0, y=70,)

pdf.set_font_size(11)
pdf.set_text_color(255,0,0)

#pdf.text(x=45, y=150, text=f"{name} took CS50")
pdf.text(x=110, y=150, text='print(f"I Love {CS50}P")')

pdf.output("mycshirt.pdf")



