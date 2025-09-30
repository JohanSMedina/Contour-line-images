# Procedural Topographic Pattern Generator

This project generates **procedural contour line patterns** using Python, NumPy, and Matplotlib.  
The output can be exported both as **raster images (PNG)** or as **vector graphics (SVG)**, which makes it suitable for digital artwork, laser cutting, or further editing in vector design software (e.g., Inkscape, Illustrator).

---

## 📸 Example Output
<img width="9418" height="9418" alt="topografia" src="https://github.com/user-attachments/assets/ae765f9f-9c1e-4b80-9f99-36ac7bf9c6ef" />


---

## 🚀 Features
- Procedurally generated contour line patterns (different each run).
- Adjustable grid resolution, number of contour lines, and randomness.
- Custom image size (in cm, with conversion to inches for Matplotlib).
- Export in:
  - **PNG** → high-resolution raster format (300 dpi for printing).
  - **SVG** → scalable vector format for design and fabrication.

---

## 🛠 Requirements
- Python 3.8+
- NumPy
- Matplotlib

Install dependencies using a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

pip install numpy matplotlib
