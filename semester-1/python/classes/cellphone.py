class CellPhone:
    def __init__(self, manufacturer, model, price):
        self.manufacturer = manufacturer
        self.model = model
        self.price = price
    def set_manufacturer(self, manufacturer):
        self.manufacturer = manufacturer
    def set_model(self, model):
        self.model = model
    def set_price(self, price):
        self.price = price
    def get_manufacturer(self):
        return self.manufacturer
    def get_model(self):
        return self.model
    def get_price(self):
        return self.price
    

    