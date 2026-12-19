"""Sinh file testcase .xlsx (theo import_template/mau_kiem_thu.xlsx) và .md từ các file JSON nguồn.

Chạy:  python3 build.py            -> sinh tất cả
       python3 build.py 05 06      -> chỉ sinh các file JSON có tên bắt đầu bằng 05, 06
Cần:   pip install openpyxl
"""
import json
import math
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

SRC = Path(__file__).resolve().parent
OUT_XLSX = SRC.parent
OUT_MD = SRC.parent

# Cột A..J giữ đúng file mẫu; K..M là cột bổ sung (mã TC, ưu tiên, tham chiếu tài liệu)
HEADERS = ["STT", "Mục đích kiểm thử", "Tiền điều kiện", "Mô tả", "Bước kiểm thử", "Kết quả mong muốn",
           "Tester kiểm thử V1", "Tester kiểm thử mới nhất", "Ghi chu", "BA nghiem thu",
           "Mã TC", "Mức ưu tiên", "Tham chiếu tài liệu"]
WIDTHS = [6.6, 24.4, 26, 32, 46, 42, 15.1, 14.5, 26, 13, 20, 11, 24]
KET_QUA_TEST = '"Đạt,Không đạt,Hủy,Chuyển nghiệm thu sau,Blocked (Bị chặn)"'
UU_TIEN = ("Cao", "Trung bình", "Thấp")
REQUIRED = ("nhom", "tien_dieu_kien", "mo_ta", "buoc", "ket_qua", "uu_tien", "tham_chieu")

THIN = Side(style="thin")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HDR_FONT = Font(name="Times New Roman", size=12, bold=True)
HDR_FILL = PatternFill("solid", fgColor="FFC9DAF8")
EXTRA_FILL = PatternFill("solid", fgColor="FFE2EFDA")
HDR_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)
BODY_FONT = Font(name="Times New Roman", size=10)
BODY_ALIGN = Alignment(vertical="top", wrap_text=True)
CENTER_TOP = Alignment(horizontal="center", vertical="top", wrap_text=True)


def strip_num(s):
    return re.sub(r"^\s*\d+[.,)]\s*", "", s).strip()


def numbered(items):
    return "\n".join(f"{i}. {strip_num(s)}" for i, s in enumerate(items, 1))


def row_height(values):
    lines = 1
    for text, width in zip(values, WIDTHS):
        chars = max(int(width * 1.25), 6)
        n = sum(max(1, math.ceil(len(part) / chars)) for part in str(text).split("\n"))
        lines = max(lines, n)
    return min(409, 14 * lines + 6)


def validate(data, name):
    errs = []
    for k in ("file", "ma", "module", "chuc_nang", "testcases"):
        if k not in data:
            errs.append(f"thiếu khóa '{k}'")
    for i, tc in enumerate(data.get("testcases", []), 1):
        for k in REQUIRED:
            if not tc.get(k):
                errs.append(f"TC #{i}: thiếu '{k}'")
        if tc.get("uu_tien") not in UU_TIEN:
            errs.append(f"TC #{i}: uu_tien '{tc.get('uu_tien')}' không hợp lệ")
        for k in ("buoc", "ket_qua"):
            if not isinstance(tc.get(k), list):
                errs.append(f"TC #{i}: '{k}' phải là list")
    if errs:
        raise SystemExit(f"[{name}] lỗi dữ liệu:\n  " + "\n  ".join(errs))


def write_xlsx(data, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Testcases"
    ws.append(HEADERS)
    for col, w in enumerate(WIDTHS, 1):
        cell = ws.cell(row=1, column=col)
        cell.font, cell.alignment, cell.border = HDR_FONT, HDR_ALIGN, BORDER
        cell.fill = EXTRA_FILL if col > 10 else HDR_FILL
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[1].height = 32

    for stt, tc in enumerate(data["testcases"], 1):
        values = [stt, tc["nhom"], tc["tien_dieu_kien"], tc["mo_ta"], numbered(tc["buoc"]), numbered(tc["ket_qua"]),
                  "", "", tc.get("ghi_chu", ""), "", tc["id"], tc["uu_tien"], tc["tham_chieu"]]
        ws.append(values)
        r = ws.max_row
        for col in range(1, len(HEADERS) + 1):
            cell = ws.cell(row=r, column=col)
            cell.font, cell.border = BODY_FONT, BORDER
            cell.alignment = CENTER_TOP if col in (1, 12) else BODY_ALIGN
        ws.row_dimensions[r].height = row_height(values)

    last = ws.max_row
    dv = DataValidation(type="list", formula1=KET_QUA_TEST, allow_blank=True)
    dv.add(f"G2:H{max(last, 2)}")
    ws.add_data_validation(dv)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{ws.cell(row=1, column=len(HEADERS)).column_letter}{last}"

    info = wb.create_sheet("Thông tin")
    info.column_dimensions["A"].width = 26
    info.column_dimensions["B"].width = 110
    rows = [("Module", data["module"]), ("Chức năng", data["chuc_nang"]), ("Mã chức năng", data["ma"]),
            ("Tài liệu nguồn", "\n".join(data.get("nguon", []))), ("Tóm tắt chức năng", data.get("tom_tat", "")),
            ("Giả định", numbered(data.get("gia_dinh", [])) or "-"),
            ("TC file gốc không đưa vào", "\n".join(data.get("bo_qua", [])) or "-"),
            ("Câu hỏi mở liên quan", "\n".join(data.get("cau_hoi_lien_quan", [])) or "-"),
            ("Tổng số testcase", len(data["testcases"])),
            ("Theo mức ưu tiên", "\n".join(f"{k}: {v}" for k, v in stats(data, "uu_tien"))),
            ("Theo nhóm", "\n".join(f"{k}: {v}" for k, v in stats(data, "nhom"))),
            ("Ngày sinh file", date.today().strftime("%d/%m/%Y"))]
    for k, v in rows:
        info.append([k, v])
        r = info.max_row
        info.cell(row=r, column=1).font = Font(name="Times New Roman", size=11, bold=True)
        info.cell(row=r, column=2).font = Font(name="Times New Roman", size=11)
        for c in (1, 2):
            info.cell(row=r, column=c).alignment = BODY_ALIGN
            info.cell(row=r, column=c).border = BORDER
        n = sum(max(1, math.ceil(len(p) / 130)) for p in str(v).split("\n"))
        info.row_dimensions[r].height = min(409, 15 * n + 4)
    wb.save(path)


def stats(data, key):
    c = Counter(tc[key] for tc in data["testcases"])
    if key == "uu_tien":
        return [(k, c[k]) for k in UU_TIEN if c[k]]
    seen = []
    for tc in data["testcases"]:
        if tc[key] not in seen:
            seen.append(tc[key])
    return [(k, c[k]) for k in seen]


def md_cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def md_list(items):
    return "<br>".join(f"{i}. {md_cell(strip_num(x))}" for i, x in enumerate(items, 1))


def write_md(data, path):
    L = [f"# {data['ma']} - {data['chuc_nang']}", "",
         f"> Module: **{data['module']}** · Tổng: **{len(data['testcases'])}** testcase · "
         f"File Excel: `{data['file']}.xlsx` · Sinh từ `_source/{data['file']}.json` (không sửa tay file này)", ""]
    if data.get("nguon"):
        L += ["**Tài liệu nguồn:** " + "; ".join(data["nguon"]), ""]
    if data.get("tom_tat"):
        L += ["**Tóm tắt:** " + data["tom_tat"], ""]
    if data.get("gia_dinh"):
        L += ["**Giả định:**", ""] + [f"{i}. {g}" for i, g in enumerate(data["gia_dinh"], 1)] + [""]
    if data.get("cau_hoi_lien_quan"):
        L += ["**Câu hỏi mở liên quan** (xem `claude_docs/momora/pdr/cau_hoi_mo.md`): " + "; ".join(data["cau_hoi_lien_quan"]), ""]
    if data.get("bo_qua"):
        L += ["**Test case của file gốc không đưa vào (nhóm X, B theo review):**", ""] + [f"- {b}" for b in data["bo_qua"]] + [""]
    L += ["**Thống kê:** " + " · ".join(f"{k} {v}" for k, v in stats(data, "uu_tien")), "",
          "## Danh sách", "", "| Mã TC | Nhóm | Mô tả | Các bước thực hiện | Kết quả mong muốn | Ưu tiên |", "|---|---|---|---|---|---|"]
    L += [f"| {tc['id']} | {md_cell(tc['nhom'])} | {md_cell(tc['mo_ta'])} | {md_list(tc['buoc'])} | {md_list(tc['ket_qua'])} | {tc['uu_tien']} |" for tc in data["testcases"]]
    L += ["", "## Chi tiết", ""]
    for tc in data["testcases"]:
        L += [f"### {tc['id']} - {tc['mo_ta']}", "",
              f"- **Nhóm:** {tc['nhom']} · **Ưu tiên:** {tc['uu_tien']} · **Tham chiếu:** {tc['tham_chieu']}",
              f"- **Tiền điều kiện:** {tc['tien_dieu_kien']}", "- **Bước kiểm thử:**"]
        L += [f"  {i}. {strip_num(s)}" for i, s in enumerate(tc["buoc"], 1)]
        L += ["- **Kết quả mong muốn:**"]
        L += [f"  {i}. {strip_num(s)}" for i, s in enumerate(tc["ket_qua"], 1)]
        if tc.get("ghi_chu"):
            L += [f"- **Ghi chú:** {tc['ghi_chu']}"]
        L += [""]
    path.write_text("\n".join(L), encoding="utf-8")


def write_index(all_data):
    total = sum(len(d["testcases"]) for d in all_data)
    L = ["# Bộ testcase theo User Story (Epic 1, Epic 2) - Web quản trị Momora", "",
         "> Sinh tự động bởi `_source/build.py`. Muốn sửa testcase: sửa file JSON trong `_source/` rồi chạy lại `python3 build.py`.",
         "> Nguồn: `docs/testcases_from_ai_team/` (đã review, chuẩn hóa) và bộ chức năng `docs/testcases/`. Review: `pdr/review_testcases_ai_team.md`.", "",
         f"**Tổng: {total} testcase / {len(all_data)} chức năng.**", "",
         "| # | Module | Chức năng | Mã | Số TC | Cao | Trung bình | Thấp | Excel | Markdown |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for d in all_data:
        c = Counter(tc["uu_tien"] for tc in d["testcases"])
        L.append(f"| {d['file'][:2]} | {d['module']} | {d['chuc_nang']} | {d['ma']} | {len(d['testcases'])} | "
                 f"{c['Cao']} | {c['Trung bình']} | {c['Thấp']} | `{d['file']}.xlsx` | [{d['file']}.md]({d['file']}.md) |")
    L += ["", "## Quy ước", "",
          "- Mã TC: `TC_<Mã chức năng>_<số thứ tự 3 chữ số>`, đánh lại tự động theo thứ tự trong file JSON.",
          "- Cột Excel A..J giữ nguyên theo `import_template/mau_kiem_thu.xlsx`; K..M (Mã TC, Mức ưu tiên, Tham chiếu tài liệu) là cột bổ sung.",
          "- Cột Tester kiểm thử V1 / mới nhất có danh sách chọn: Đạt, Không đạt, Hủy, Chuyển nghiệm thu sau, Blocked (Bị chặn).",
          "- Ghi chú \"Chờ xác nhận Q-xx\": kết quả mong muốn đang viết theo SRS, cần BA xác nhận (xem `pdr/cau_hoi_mo.md`).",
          "- Vai trò dùng tên theo SRS v1.2: CSKH (trước là Lễ tân), IT vận hành (trước là Nhân viên IT)."]
    (OUT_MD / "README.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    prefixes = sys.argv[1:]
    files = sorted(SRC.glob("*.json"))
    all_data = []
    for f in files:
        if prefixes and not any(f.stem.startswith(p) for p in prefixes):
            continue
        data = json.loads(f.read_text(encoding="utf-8"))
        validate(data, f.name)
        for i, tc in enumerate(data["testcases"], 1):
            tc["id"] = f"TC_{data['ma']}_{i:03d}"
        all_data.append(data)
        write_xlsx(data, OUT_XLSX / f"{data['file']}.xlsx")
        write_md(data, OUT_MD / f"{data['file']}.md")
        print(f"{data['file']}: {len(data['testcases'])} TC")
    if not prefixes:
        write_index(all_data)
        print(f"Tổng: {sum(len(d['testcases']) for d in all_data)} TC / {len(all_data)} file")


if __name__ == "__main__":
    main()
