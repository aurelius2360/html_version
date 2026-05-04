import subprocess
import os

def convert_pdf_to_html(pdf_file="srm_5.pdf", zoom=3):
    """
    Convert PDF to HTML using pdf2htmlEX with maximum layout accuracy.
    Works on Windows.
    """
    if not os.path.exists(pdf_file):
        raise FileNotFoundError(f"PDF file not found: {pdf_file}")
    
    output_html = os.path.splitext(pdf_file)[0] + ".html"
    
    # High accuracy command for best layout + logo quality
    cmd = [
        "pdf2htmlEX.exe",                     # Important: use .exe on Windows
        "--zoom", str(zoom),                  # Try 3, 4, or 5 for better accuracy
        "--font-size-multiplier", "1",        # Very important for layout fidelity
        "--correct-text-visibility", "1",
        "--fallback", "0",
        "--embed-image", "1",
        "--embed-font", "1",
        "--embed-css", "1",
        "--embed-javascript", "0",
        "--dest-dir", ".",                    # Save in current folder
        pdf_file,
        output_html
    ]
    
    try:
        print("Starting conversion... (this may take a while for complex PDFs)")
        result = subprocess.run(cmd, check=True, capture_output=True, text=True, shell=False)
        print("✅ Conversion completed successfully!")
        print(f"Output file: {output_html}")
        
        # Optional: Automatically open the HTML in your default browser
        # import webbrowser
        # webbrowser.open(output_html)
        
        return output_html
        
    except FileNotFoundError:
        print("❌ Error: pdf2htmlEX.exe not found!")
        print("Make sure you extracted it to C:\\pdf2htmlEX and added it to PATH")
        print("Or run the script from the folder where pdf2htmlEX.exe is located.")
        raise
    except subprocess.CalledProcessError as e:
        print("❌ Conversion failed:")
        print(e.stderr)
        raise

# ==================== Usage ====================
if __name__ == "__main__":
    # Put your srm_5.pdf in the same folder as this script
    html_file = convert_pdf_to_html("srm_5.pdf", zoom=4)   # Try zoom=4 or 5 if logo looks off