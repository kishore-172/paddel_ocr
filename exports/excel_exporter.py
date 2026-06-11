from openpyxl import Workbook


def export_excel(
    invoice_data,
    filename="invoice.xlsx"
):

    wb = Workbook()

    ws = wb.active

    ws.title = "Invoice"

    row = 1

    for k, v in invoice_data.items():

        ws.cell(row=row, column=1, value=k)

        ws.cell(row=row, column=2, value=str(v))

        row += 1

    wb.save(filename)

    return filename