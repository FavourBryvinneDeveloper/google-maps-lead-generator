
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from datetime import datetime
from pathlib import Path
import re


def export_to_excel(businesses, category, location):

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Business Leads"

    # Report heading
    sheet.merge_cells("A1:D1")
    sheet["A1"] = "BUSINESS LEADS REPORT"
    sheet["A1"].font = Font(
        bold=True, size=16, color="FFFFFF"
    )
    sheet["A1"].fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )
    sheet["A1"].alignment = Alignment(horizontal="center")

    # Search information
    sheet["A3"] = "Business Category"
    sheet["B3"] = category.title()
    sheet["A4"] = "Search Location"
    sheet["B4"] = location.title()
    sheet["A5"] = "Report Generated"
    sheet["B5"] = datetime.now().strftime("%d %B %Y, %I:%M %p")
    sheet["A6"] = "Total Businesses"
    sheet["B6"] = len(businesses)

    for row in range(3, 7):
        sheet[f"A{row}"].font = Font(bold=True)

    # Business information
    headers = [
        "Business Name",
        "Address",
        "Phone Number",
        "Website"
    ]

    header_row = 8
    sheet.append([])
    sheet.append(headers)

    for cell in sheet[header_row]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="1F4E78",
            end_color="1F4E78",
            fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    for business in businesses:
        name = business.get("displayName", {})
        if isinstance(name, dict):
            name = name.get("text", "Unknown")

        address = business.get("formattedAddress", "Not available")
        phone = business.get("nationalPhoneNumber", "Not available")
        website = business.get("websiteUri", "Not available")

        sheet.append([name, address, phone, website])

    sheet.freeze_panes = "A9"
    sheet.auto_filter.ref = f"A8:D{sheet.max_row}"

    # Column widths
    widths = [32, 45, 22, 40]

    for index, width in enumerate(widths, start=1):
        sheet.column_dimensions[
            get_column_letter(index)
        ].width = width

    # Clean filename
    clean_category = re.sub(r'[^\w-]', '_', category.lower())
    clean_location = re.sub(r'[^\w-]', '_', location.lower())

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{clean_category}_{clean_location}_{timestamp}.xlsx"

    try:
        reports_folder = Path(__file__).resolve().parent / "reports"
        reports_folder.mkdir(exist_ok=True)

        output_path = reports_folder / filename
        workbook.save(output_path)

        print(f"\nReport successfully exported to: {output_path}")

    except PermissionError:
        print("Error: Close the Excel file and try again.")

    except Exception as error:
        print("Export failed:", error)
