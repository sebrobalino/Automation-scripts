import fitz  # PyMuPDF
import os
import sys

def add_border(input_pdf_path, left=15, right=15, top=15, bottom=15, thickness=10):
    try:
        doc = fitz.open(input_pdf_path) #open pdf

        # uses default values to calculate border rectangle and draw on each page
        for page in doc:
            page_rect = page.rect
            border_rect = fitz.Rect(page_rect.x0 + left, page_rect.y0 + top, page_rect.x1 - right, page_rect.y1 - bottom)

            page.draw_rect(border_rect, width=thickness)
        
        # splits input path, builds new output path, saves new output pdf
        base, _ = os.path.splitext(input_pdf_path)
        output_pdf_path = f"{base}_framed.pdf"
        doc.save(output_pdf_path)

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if 'doc' in locals():
            doc.close() #close pdf

def main():
    if len(sys.argv) != 2:  # if incorrect number of arguments
        print("Usage: python pdf_borders.py <path_to_pdf>")
        sys.exit(1)

    input_pdf = sys.argv[1]  # if correct number of arguments, 2nd argument is input path

    try:
        add_border(input_pdf)  # adding border
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
