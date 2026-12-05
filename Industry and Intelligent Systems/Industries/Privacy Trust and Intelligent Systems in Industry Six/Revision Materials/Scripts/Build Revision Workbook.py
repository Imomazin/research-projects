"""Build Revision Analysis Workbook.xlsx from the regenerated tables, the HAI units and the table verification."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from common import OUT, HERE

T = OUT / "Tables"
FONT, BOLD = Font(name="Calibri Light", size=10.5), Font(name="Calibri Light", size=10.5, bold=True)
HEAD, BAND = PatternFill("solid", fgColor="D9D9D9"), PatternFill("solid", fgColor="F2F2F2")
wb = Workbook(); wb.remove(wb.active)

def sheet(name, df, widths=None):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in row])
    for r, row in enumerate(ws.iter_rows(), start=1):
        for c in row:
            c.font = BOLD if r == 1 else FONT
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if r == 1: c.fill = HEAD
            elif r % 2 == 1: c.fill = BAND
    for i, col in enumerate(df.columns, start=1):
        width = (widths or {}).get(col) or min(60, max(10, int(max([len(str(col))] + [len(str(v)) for v in df[col]]) * 1.05)))
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    return ws

index = pd.DataFrame([
    ["Purpose", "Revision-stage results behind Tables A3 to A6 of industries-4695956 and their verification against the manuscript."],
    ["Sources", "Every sheet is generated from the CSV files in Revision Materials/Outputs by the scripts in Revision Materials/Scripts."],
    ["Seeds", "Confirmatory seeds 1 to 10 (1 to 5 for RT-IoT2022). Table A3 noise: [2026, crc32(task|design), seed, 100·εC, repetition]. Table A6 noise: [77, crc32(task|design), seed, 10·εC, repetition]."],
    ["Policy", "αmiss = 0.10, αfalse alarm = 0.05, δtest = 0.04, δcount = 0.01, 26-bin frozen grid, Skellam μ from calibrate_skellam_mu(εC, 1e-5)."],
    ["Repetitions", "Noise repetitions are draws within a run; they are not independent observations of the federation."],
    ["Verification", "Sheet Verification compares each printed cell of Tables A3 to A6 in the second-revision manuscript with the regenerated value."],
], columns=["Item", "Description"])
sheet("Index", index, {"Item": 16, "Description": 110})
tm = pd.read_csv(HERE.parent / "Table Map.csv")
ws = sheet("Table Map", tm, {"Manuscript item": 28, "Content": 40, "Scripts in run order": 50, "Raw outputs": 50, "Table file": 34})
for name in ("Table A3", "Table A4", "Table A5", "Table A6"):
    sheet(name, pd.read_csv(T / f"{name}.csv"))
sheet("HAI Units", pd.read_csv(OUT / "HAI Calibration Units.csv"))
v = OUT / "Table Verification second revision.csv"
if v.exists():
    sheet("Verification", pd.read_csv(v), {"printed": 34, "regenerated": 34, "row": 44})
wb.save(HERE.parent / "Revision Analysis Workbook.xlsx")
print("workbook written")
