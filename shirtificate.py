from fpdf import FPDF


def main():
    name = input("Name: ").strip()
    create_shirtificate(name)


def create_shirtificate(name):
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False, margin=0)
    pdf.add_page()

    # العنوان في الأعلى متمركز أفقيًا
    pdf.set_font("Helvetica", size=24)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 25, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")

    # صورة التيشيرت متمركزة أفقيًا
    page_width = pdf.w
    img_width = 190
    x_pos = (page_width - img_width) / 2
    pdf.image("shirtificate.png", x=x_pos, y=50, w=img_width)

    # اسم المستخدم باللون الأبيض فوق التيشيرت
    pdf.set_font("Helvetica", size=22)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(x_pos, 105)
    pdf.cell(img_width, 15, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
