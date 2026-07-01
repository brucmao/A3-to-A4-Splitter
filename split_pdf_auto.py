import sys
import os
import copy
from pypdf import PdfReader, PdfWriter
import pdfplumber

def auto_detect_split_x(page_plumber, page_pypdf):
    width = float(page_pypdf.mediabox.width)
    height = float(page_pypdf.mediabox.height)
    center = width / 2
    
    # Range to search for vertical gap
    search_min = center - 120
    search_max = center + 120
    
    chars = page_plumber.chars
    occupied_intervals = []
    
    for char in chars:
        x0 = float(char['x0'])
        x1 = float(char['x1'])
        top = float(char['top'])
        bottom = float(char['bottom'])
        
        # Ignore headers and footers (keep text between 80pt and height - 80pt)
        if top > 80 and bottom < height - 80:
            if x0 < search_max and x1 > search_min:
                occupied_intervals.append((x0, x1))
                
    if not occupied_intervals:
        return center
        
    # Merge overlapping intervals
    occupied_intervals.sort()
    merged = []
    for start, end in occupied_intervals:
        if not merged or merged[-1][1] < start:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
            
    # Find gaps in [search_min, search_max]
    gaps = []
    current_x = search_min
    for start, end in merged:
        if start > current_x:
            gaps.append((current_x, start))
        current_x = max(current_x, end)
    if current_x < search_max:
        gaps.append((current_x, search_max))
        
    best_gap = None
    best_score = -1
    for g_start, g_end in gaps:
        g_width = g_end - g_start
        g_center = (g_start + g_end) / 2
        distance_to_center = abs(g_center - center)
        # Score favors wider gaps that are closer to the center
        score = g_width - 0.5 * distance_to_center
        if score > best_score:
            best_score = score
            best_gap = (g_start, g_end)
            
    if best_gap:
        return (best_gap[0] + best_gap[1]) / 2
    return center

def split_pdf(input_pdf_path, output_pdf_path=None):
    if not os.path.exists(input_pdf_path):
        print(f"Error: File not found: {input_pdf_path}")
        return
        
    if not output_pdf_path:
        base, ext = os.path.splitext(input_pdf_path)
        output_pdf_path = f"{base}_A4{ext}"
        
    print(f"Processing: {os.path.basename(input_pdf_path)}")
    
    # Read with pdfplumber for character analysis
    with pdfplumber.open(input_pdf_path) as pdf_plumber:
        # Read with pypdf for writing
        reader = PdfReader(input_pdf_path)
        writer = PdfWriter()
        
        total_pages = len(reader.pages)
        print(f"Total pages: {total_pages}")
        
        for i in range(total_pages):
            page_pypdf = reader.pages[i]
            page_plumber = pdf_plumber.pages[i]
            
            mb = page_pypdf.mediabox
            width = float(mb.width)
            height = float(mb.height)
            
            if width > height:
                # Detect the optimal split x coordinate
                split_x = auto_detect_split_x(page_plumber, page_pypdf)
                shift = split_x - (width / 2)
                print(f"  Page {i+1}: Landscape. Auto-detected split at x={split_x:.2f} (shift={shift:.2f}pt)")
                
                # Left half (Page A)
                page_left = copy.deepcopy(page_pypdf)
                page_left.mediabox.right = split_x
                page_left.cropbox.right = split_x
                writer.add_page(page_left)
                
                # Right half (Page B)
                page_right = copy.deepcopy(page_pypdf)
                page_right.mediabox.left = split_x
                page_right.cropbox.left = split_x
                writer.add_page(page_right)
            else:
                print(f"  Page {i+1}: Portrait. Keeping as is.")
                writer.add_page(page_pypdf)
                
        with open(output_pdf_path, "wb") as f:
            writer.write(f)
            
    print(f"Success! Saved split PDF to:\n  {output_pdf_path}\n")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        split_pdf(sys.argv[1])
    else:
        # Default fallback to the test paper in the directory
        default_file = r"C:\Users\bruce\Desktop\test\能力测试卷1.pdf"
        if os.path.exists(default_file):
            split_pdf(default_file)
        else:
            print("Please specify the PDF file path. Usage: python split_pdf_auto.py <filename>")
