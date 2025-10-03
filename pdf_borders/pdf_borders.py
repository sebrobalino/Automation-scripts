import fitz  # type: ignore # PyMuPDF
import os
import sys
import argparse

def add_frame(input_pdf_path, left=15, right=15, top=15, bottom=15, thickness = 3):
    try:
        doc = fitz.open(input_pdf_path)
    
        for page in doc:
            page_rect = page.rect
            frame_rect = fitz.Rect(page_rect.x0 + left, page_rect.y0 + top, page_rect.x1 - right, page_rect.y1 - bottom)

            page.draw_rect(frame_rect, width=thickness)
        
        base, _ = os.path.splitext(input_pdf_path)
        output_pdf_path = f"{base}_framed.pdf"
        doc.save(output_pdf_path)

    except UnicodeDecodeError:
        print("Error: Input file path contains encoding issue. Please check the file path and try again. (File path must be UTF-8 encoded)")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if 'doc' in locals():
            doc.close()

def main():
    parser = argparse.ArgumentParser(description = ("add rectangle frame to each page of a PDF document. \n"
    "Flags: --1 (left), --r (right), --t (top), --b (bottom), --th (thickness)"), formatter_class=argparse.RawTextHelpFormatter)

    parser.add_argument("input_pdf", help="Path to the input PDF file")
    parser.add_argument("--l", type=int, default=15, help="Left margin")
    parser.add_argument("--r", type=int, default=15, help="Right margin")
    parser.add_argument("--t", type=int, default=15, help="Top margin")
    parser.add_argument("--b", type=int, default=15, help="Bottom margin")
    parser.add_argument("--th", type=int, default=3, help="Frame thickness")

    try:
        args = parser.parse_args()
        add_frame(args.input_pdf, left=args.l, right=args.r, top=args.t, bottom=args.b, thickness=args.th)
    except Exception as e:
        print(f"Error: {e}\n")
        parser.print_usage()
        sys.exit(1)

if __name__ == "__main__":
    main()
