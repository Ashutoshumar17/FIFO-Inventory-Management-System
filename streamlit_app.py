import csv
import io
from pathlib import Path

import streamlit as st

from main import Inventory


st.set_page_config(page_title="FIFO Inventory", page_icon="📦", layout="centered")
st.title("FIFO Inventory Management")
st.write("Upload a transaction CSV to calculate the remaining inventory using FIFO.")

uploaded_file = st.file_uploader("Transaction CSV", type="csv")

if uploaded_file is None:
    sample_path = Path(__file__).with_name("transaction.csv")
    transaction_text = sample_path.read_text(encoding="utf-8-sig")
    st.caption("Showing results for the included transaction.csv sample.")
else:
    try:
        transaction_text = uploaded_file.getvalue().decode("utf-8-sig")
    except UnicodeDecodeError:
        st.error("The uploaded file must use UTF-8 encoding.")
        st.stop()

try:
    reader = csv.DictReader(io.StringIO(transaction_text))
    required_fields = {"Voucher", "Type", "Qty", "Rate"}
    if reader.fieldnames is None or not required_fields.issubset(reader.fieldnames):
        st.error("CSV must include these columns: Voucher, Type, Qty, and Rate.")
        st.stop()

    transactions = list(reader)
except csv.Error as error:
    st.error(f"Could not read the CSV: {error}")
    st.stop()

if not transactions:
    st.error("The transaction CSV contains no transaction rows.")
    st.stop()

for row_number, row in enumerate(transactions, start=2):
    if any(not row.get(field) for field in ("Voucher", "Type", "Qty")):
        st.error(f"Row {row_number} is missing a Voucher, Type, or Qty value.")
        st.stop()
    if row["Type"] not in {"Purchase", "Sale"}:
        st.error(f"Row {row_number} has an unsupported Type; use Purchase or Sale.")
        st.stop()
    if row["Type"] == "Purchase" and not row.get("Rate"):
        st.error(f"Row {row_number} is missing the purchase Rate.")
        st.stop()
    try:
        quantity = int(row["Qty"])
        if quantity <= 0:
            raise ValueError
        rate = int(row["Rate"]) if row["Type"] == "Purchase" else 0
        if row["Type"] == "Purchase" and rate <= 0:
            raise ValueError
    except ValueError:
        st.error(f"Row {row_number} must have a positive whole-number Qty and purchase Rate.")
        st.stop()
    row["Qty"] = str(quantity)
    row["Rate"] = str(rate)

with st.expander("Transactions"):
    st.dataframe(transactions, use_container_width=True, hide_index=True)

remaining_stock = Inventory().process_transactions(transactions)
st.subheader("Remaining inventory")

if remaining_stock:
    st.dataframe(
        [
            {
                "Voucher": item["Voucher"],
                "Remaining Qty": item["Qty"],
                "Rate": item["Rate"],
            }
            for item in remaining_stock
        ],
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info("No stock remaining.")

report = io.StringIO()
writer = csv.writer(report)
writer.writerow(["Voucher", "Remaining Qty", "Rate"])
for item in remaining_stock:
    writer.writerow([item["Voucher"], item["Qty"], item["Rate"]])

st.download_button(
    "Download stock report",
    data=report.getvalue(),
    file_name="stock_report.csv",
    mime="text/csv",
)
