import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import tempfile, os

st.set_page_config(page_title="GreenPulse AI", layout="wide")

def calculate_score(e, w, wa):
    return max(0, min(100, 85 - (e*0.3 + w*0.2 + wa*0.2)))

def carbon_impact(e, w, wa):
    return round(e*4 + w*2 + wa*3, 2)

def esg_grade(score):
    if score >= 85: return "A"
    if score >= 70: return "B"
    if score >= 55: return "C"
    return "D"

def generate_pdf(score, carbon, grade, savings):
    f = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    c = canvas.Canvas(f.name, pagesize=A4)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, 800, "GreenPulse AI – ESG Report")
    c.setFont("Helvetica", 12)
    c.drawString(50, 760, f"Sustainability Score: {score}")
    c.drawString(50, 740, f"Carbon Impact: {carbon} tCO₂")
    c.drawString(50, 720, f"ESG Grade: {grade}")
    c.drawString(50, 700, f"Estimated Savings: ₹{savings}")
    c.save()
    return f.name

st.title("🌱 GreenPulse AI — Enterprise Sustainability Dashboard")

role = st.selectbox("Login As", ["Executive", "Facility Manager", "Student"])

if role == "Facility Manager":
    e = st.slider("Energy Change (%)", -20, 30, 5)
    w = st.slider("Water Change (%)", -20, 30, 3)
    wa = st.slider("Waste Change (%)", -20, 30, 2)

    if st.button("Run Simulation"):
        score = calculate_score(e, w, wa)
        carbon = carbon_impact(e, w, wa)
        grade = esg_grade(score)

        st.metric("Sustainability Score", score)
        st.metric("Carbon Impact", carbon)
        st.metric("ESG Grade", grade)

        pdf = generate_pdf(score, carbon, grade, abs(carbon)*1500)
        with open(pdf, "rb") as f:
            st.download_button("⬇️ Download ESG PDF", f, "GreenPulse_ESG_Report.pdf")
        os.remove(pdf)

elif role == "Executive":
    st.metric("Sustainability Score", "82")
    st.metric("Carbon Footprint (YTD)", "1,420 tCO₂")
    st.metric("ESG Grade", "A")

else:
    st.success("You helped reduce energy usage by 12% 🌟")
