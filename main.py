import csv


class Inventory:

    def welcome(self):
        print("Welcome to FIFO Inventory System")

    def read_transaction(self):

        with open("transaction.csv", "r") as file:
            reader = csv.DictReader(file)
            return list(reader)

    def process_transactions(self, rows):

        stock = []

        for row in rows:

            if row["Type"] == "Purchase":

                purchase = {
                    "Voucher": row["Voucher"],
                    "Qty": int(row["Qty"]),
                    "Rate": int(row["Rate"])
                }

                stock.append(purchase)

            elif row["Type"] == "Sale":

                sale_qty = int(row["Qty"])

                print(f"\nProcessing Sale: {sale_qty} units")

                while sale_qty > 0:

                    if not stock:
                        print("Error: Not enough stock available!")
                        break

                    oldest_purchase = stock[0]

                    print(
                        f"Checking {oldest_purchase['Voucher']} "
                        f"with {oldest_purchase['Qty']} units"
                    )

                    if oldest_purchase["Qty"] <= sale_qty:

                        print(
                            f"Using all {oldest_purchase['Qty']} units "
                            f"from {oldest_purchase['Voucher']}"
                        )

                        sale_qty -= oldest_purchase["Qty"]

                        stock.pop(0)

                    else:

                        print(
                            f"Using {sale_qty} units "
                            f"from {oldest_purchase['Voucher']}"
                        )

                        oldest_purchase["Qty"] -= sale_qty

                        sale_qty = 0

        return stock

    def save_stock_report(self, stock):

        with open("stock_report.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Voucher", "Remaining Qty", "Rate"])

            for item in stock:

                writer.writerow([
                    item["Voucher"],
                    item["Qty"],
                    item["Rate"]
                ])

    def display_remaining_stock(self, stock):

        print("\n")
        print("=" * 40)
        print("Remaining Inventory")
        print("=" * 40)

        if not stock:
            print("No stock remaining.")
            return

        for item in stock:

            print(f"Voucher : {item['Voucher']}")
            print(f"Quantity: {item['Qty']}")
            print(f"Rate    : {item['Rate']}")
            print("-" * 30)


def main():

    inventory = Inventory()

    inventory.welcome()

    rows = inventory.read_transaction()

    stock = inventory.process_transactions(rows)

    inventory.display_remaining_stock(stock)

    inventory.save_stock_report(stock)

    print("\nStock report generated successfully!")
    print("File saved as: stock_report.csv")


if __name__ == "__main__":
    main()