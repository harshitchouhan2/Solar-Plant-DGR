from Solar_Plant_DGR import Prepare_DGR,DGR
from config import TEST_DATA,SHEET_HEADERS,SHEET_NAMES

dgr = Prepare_DGR(sheet_name=SHEET_NAMES,header_name=SHEET_HEADERS)
wb = dgr.create_first_time_workbook()

dgr.freeze_all_sheet_row(wb)
dgr.update_dgr_for_today(wb,TEST_DATA)
dgr.update_dgr_for_today(wb,TEST_DATA)
dgr.save_dgr(wb)