# extract_pages.py
# DOB: 2004-08-10
#Name:Krishnam raju
from pypdf import PdfReader

birth_day = 10
birth_year = 2004

pdf_path = r"D:\VDK_hw2\goblet_of_fire.pdf"

def year_page(year: int) -> int:
    # Assignment rule:
    # 2000 -> 100, 2001 -> 101, etc.
    if year >= 2000:
        return 100 + (year - 2000)
    return year % 100

def safe_start_page(requested_page: int, total_pages: int) -> int:
    """
    If requested page exceeds total pages,
    wrap around using modulo so it stays inside range.
    (Explained in submission PDF)
    """
    if requested_page > total_pages:
        requested_page = requested_page % total_pages
        if requested_page == 0:
            requested_page = total_pages
    return requested_page

def extract_10_pages(start_page_1indexed: int, out_file: str):
    reader = PdfReader(pdf_path)
    total = len(reader.pages)

    start_page_1indexed = safe_start_page(start_page_1indexed, total)

    start0 = start_page_1indexed - 1
    end0 = min(total, start0 + 10)

    text = []
    for i in range(start0, end0):
        text.append(reader.pages[i].extract_text() or "")

    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n\n".join(text))

    print(f"{out_file} created from pages {start0+1} to {end0}")

# Create file1.txt (birth day pages)
extract_10_pages(birth_day, "file1.txt")

# Create file2.txt (birth year rule pages)
extract_10_pages(year_page(birth_year), "file2.txt")

print("DONE ✅ Both files created successfully.")