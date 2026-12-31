import cellphone
def main():
    model = input("Enter the model of the cell phone: ")
    manufacturer = input("Enter the manufacturer of the cell phone: ")
    price = float(input("Enter the price of the cell phone: "))
    my_phone = cellphone.CellPhone(manufacturer, model, price)
    print("Manufacturer:", my_phone.get_manufacturer())
    print("Model:", my_phone.get_model())
    print("Price:", my_phone.get_price())

if __name__ == "__main__":
    main()