# FIFO Inventory Management System

## Description
A Python-based inventory management system that implements the FIFO
(First In First Out) inventory valuation method.

## Features
- Read transactions from CSV
- FIFO inventory processing
- Purchase and sale management
- Generate stock report
- Object-Oriented Programming (OOP)

## Technologies Used
- Python
- CSV Module

## How to Run

1. Clone the repository
2. Place transaction.csv in the project folder
3. Run:

python main.py

## Sample Output

(Insert screenshot)

## Author

Ashutosh Kumar

## Run the Streamlit app

Install the requirements and start the web app:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The app loads the included `transaction.csv` by default. Upload another CSV with
`Voucher`, `Type`, `Qty`, and `Rate` columns to process different transactions.
Purchase rows need a positive whole-number rate; sale rows can leave `Rate` blank.
Download the calculated result as `stock_report.csv`.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), select **Create app**.
3. Choose this repository, the `main` branch, and `streamlit_app.py` as the app file.
4. Deploy the app.
