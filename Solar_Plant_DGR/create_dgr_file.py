from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.worksheet import Worksheet
from datetime import datetime
from zoneinfo import ZoneInfo
from typing import Any

class Prepare_DGR:
    # Initialize the class with the required sheet names and their headers.
    # sheet_name contains the names of worksheets to be created.
    # header_name contains the headers that will be added to each worksheet.
    def __init__(self,sheet_name:list[str],header_name:dict[str,list[str]]) -> None:
        self.sheet_names = sheet_name
        self.header_name = header_name

    # Create a new Excel workbook.
    def create_workbook(self)->Workbook:
        wb = Workbook()
        return wb
    
    # Create a new worksheet inside the provided workbook.
    # Returns the newly created worksheet.
    def create_work_sheet(self,wb:Workbook,sheetname:str="sheet")->Worksheet:
        return wb.create_sheet(sheetname)
        
    # Delete a worksheet from the workbook.
    # sheetname is the worksheet object that needs to be removed.
    def delete_sheet(self,wb:Workbook,sheet:Worksheet)->None:
        wb.remove(sheet)

    # Rename an existing worksheet.
    # ws is the worksheet that needs to be renamed.
    def rename_sheet(self,ws:Worksheet,new_sheetname:str)->None:
        ws.title = new_sheetname
        return
    
    # Get the currently active worksheet from the workbook.
    def active_sheet(self,wb:Workbook)->Worksheet:
        ws = wb.active
        return ws
    
    # Change the active worksheet of the workbook.
    # new_sheetname is the name of the worksheet that should become active.
    # Returns the newly active worksheet.
    def change_active_sheet(self,wb:Workbook,new_sheetname:str)->Worksheet:
        wb.active = wb.sheetnames.index(new_sheetname)
        return wb.active
    
    # Return the names of all worksheets available in the workbook.
    def print_all_sheets(self,wb:Workbook)->list[str]:
        return wb.sheetnames
    
    # Load an existing Excel workbook from a file.
    # filename should contain the path or name of the Excel file.
    def load_existing_workbook(self,filename:str)->Workbook:
        wb = load_workbook(filename)
        return wb
    
    # Save the generated DGR workbook as an Excel file.
    # If filename is not provided, the current India date and time
    # will be used to automatically generate the filename.
    def save_dgr(self,wb:Workbook,filename:str|None=None)->None:
        if filename is None:
            india_time = datetime.now(ZoneInfo("Asia/Kolkata"))
            date = india_time.strftime("%Y-%m-%d")
            time = india_time.strftime("%H-%M-%S")
            filename = f"{date}_{time}"

        wb.save(f"DGR_{filename}.xlsx")
        return

    # Validation functions

    # Check whether a particular worksheet exists in the workbook.
    # Returns True if the worksheet exists, otherwise False.
    def is_sheet_exist(self,wb:Workbook,sheet_name:str)->bool:
        sheet_names = self.print_all_sheets(wb)
        return sheet_name in sheet_names
    
    # Check whether a particular header exists in a worksheet.
    # Returns True if the header exists, otherwise False.
    def is_header_exist(self,wb:Workbook,sheet_name:str,header_name:str)->bool:
        header_data = self.return_header_data(wb,sheet_name)
        return header_name in header_data[sheet_name]

    # Return Data

    # Return the first-row headers of a particular worksheet.
    # The returned dictionary contains the sheet name as the key
    # and the list of headers as its value.
    def return_header_data(self,wb:Workbook,sheet_name:str)->dict[str,list[Any]]:
        sheet = self.change_active_sheet(wb,sheet_name)
        headers = [cell.value for cell in sheet[1]]
        return {sheet_name: headers}
    
    # Return data from a particular row of a worksheet.
    # If row_no is not provided, the last available row is returned.
    def return_row_data(self,wb:Workbook,sheet_name:str,row_no:int|None=None)->list[Any]:
        sheet = self.change_active_sheet(wb,sheet_name)
        if row_no is None:
            row_no = sheet.max_row
        headers = [cell.value for cell in sheet[row_no]]
        return headers
    
    # Edit and Append Data

    # Freeze a specific row of a worksheet.
    # By default, rows above A2 will remain visible while scrolling.
    def freeze_one_row(self,ws:Worksheet,cell_to_freeze:str="A2")->None:
        ws.freeze_panes = cell_to_freeze
        return
    
    # Freeze the specified row in every worksheet of the workbook.
    def freeze_all_sheet_row(self,wb:Workbook,cell_to_freeze:str="A2")->None:
        for ws in wb.worksheets:
            ws.freeze_panes = cell_to_freeze
        return
    
    # Write a value into a specific Excel cell.
    # Example: cell_id="A1", value="Solar Plant DGR"
    def access_cell(self,ws:Worksheet,cell_id:str,value:Any)->None:
        ws[cell_id] = value
        return
    
    # Append a new row of data to a specific worksheet.
    # data should be provided as a list in the same order as the worksheet headers.
    def append_rows(self,wb:Workbook,sheetname:str,data:list[Any])->None:
        header_data = self.return_header_data(wb,sheetname)

        # Stop if the worksheet does not contain any headers.
        if not header_data[sheetname]:
            return
        
        # If the requested worksheet is already active,
        # append the data directly to the active worksheet.
        if self.active_sheet(wb).title == sheetname:
            self.active_sheet(wb).append(data)
            return

        # Otherwise, make the requested worksheet active
        # and append the data to it.
        ws = self.change_active_sheet(wb,sheetname)
        ws.append(data)
        return
    
    # Add daily DGR data to the corresponding worksheets.
    # The data dictionary should use worksheet names as keys.
    # Date strings are converted into Python date objects before
    # being written to Excel.
    def update_dgr_for_today(self,wb:Workbook,data:dict[str,dict[str,Any]])->None:
        for key in data:

            # Convert the Date string into a Python date object
            # so Excel can store it as a proper date value.
            if "Date" in data[key] and isinstance(data[key]["Date"], str):
                date = datetime.strptime(data[key]["Date"], "%Y-%m-%d").date()
                data[key]["Date"] = date

            # Convert the dictionary values into a list.
            # The order must match the worksheet header order.
            raw_data = list(data[key].values())

            # Append the prepared data to the corresponding worksheet.
            self.append_rows(wb,key,raw_data)
        return
    
    # Create and format the header row of a worksheet.
    # The header list contains the column names that will be added.
    def create_headers(self,ws:Worksheet,header:list[str])->None:

        # Add the header names to the first row.
        ws.append(header)

        # Define the font used for header cells.
        header_font = Font(name="Calibri", size=10, bold=True, color="000000",)

        # Define the background color of header cells.
        header_fill = PatternFill(start_color="C6D9F1", end_color="C6D9F1", fill_type="solid") # Dark Blue lighter 80%

        # Center the header text and allow it to wrap into multiple lines.
        header_Align = Alignment(wrap_text=True,horizontal="center", vertical="center")

        # Define a thin black border for header cells.
        thin_border_side = Side(border_style="thin", color="000000")

        # Apply the same border to all four sides of each header cell.
        header_Border = Border(
        left=thin_border_side,
        right=thin_border_side,
        top=thin_border_side,
        bottom=thin_border_side,
    )

        # Apply the formatting to every header cell.
        for col_num in range(1, len(header)+1):
            cell = ws.cell(row=1, column=col_num)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_Align
            cell.border = header_Border
            
    # Create a new workbook with all configured worksheets and headers.
    # This function is normally used when creating a DGR workbook for the first time.
    def create_first_time_workbook(self)->Workbook:
        # Create a new empty workbook.
        wb = self.create_workbook()

        # Create each worksheet defined in sheet_names.
        for sheet in self.sheet_names:

            # Create the worksheet.
            self.create_work_sheet(wb,sheet)

            # Make the newly created worksheet active.
            self.change_active_sheet(wb,sheet)

            # If headers are defined for this worksheet,
            # add and format them.
            if sheet in self.header_name:
                header = self.header_name[sheet]
                self.create_headers(wb[sheet],header)

        # Delete the default worksheet created by openpyxl.
        self.delete_sheet(wb,wb.worksheets[0])

        return wb
    
    # Add additional header/data rows to the specified worksheets.
    # headers should contain worksheet names as keys and dictionaries
    # containing the values to be appended.
    def update_second_header(self,wb:Workbook,headers:dict[str,dict[str,Any]])->None:
        for sheet in headers:

            # Stop execution if the requested worksheet does not exist.
            if not self.is_sheet_exist(wb,sheet):
                return

            # Make the requested worksheet active.
            self.change_active_sheet(wb,sheet)

            # Append the dictionary values as a new row.
            self.append_rows(wb,sheet,list(headers[sheet].values()))

        return