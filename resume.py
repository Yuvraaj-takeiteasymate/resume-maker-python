import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

st.title("📄 Resume Maker")

name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")
address = st.text_input("Address")

summary = st.text_area("Profile Summary")
skills = st.text_area("Skills (comma separated)")
education = st.text_area("Education")
experience = st.text_area("Experience")
projects = st.text_area("Projects")

def create_resume():
    file_name = "resume.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    y = height - 50

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, name)

    c.setFont("Helvetica", 10)
    y -= 25
    c.drawString(50, y, f"Email: {email}")
    y -= 15
    c.drawString(50, y, f"Phone: {phone}")
    y -= 15
    c.drawString(50, y, f"Address: {address}")

    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Profile Summary")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, summary)

    y -= 25
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Skills")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, skills)

    y -= 25
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Education")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, education)

    y -= 25
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Experience")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, experience)

    y -= 25
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Projects")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, projects)

    c.save()
    return file_name

if st.button("Generate Resume"):
    if name == "" or email == "":
        st.error("Please fill required fields (Name & Email)")
    else:
        file = create_resume()
        st.success("Resume created successfully!")

        with open(file, "rb") as f:
            st.download_button(
                label="Download Resume (PDF)",
                data=f,
                file_name="Resume.pdf",
                mime="application/pdf"
            )
