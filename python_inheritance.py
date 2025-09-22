# Base Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")


# Subclass (Inheritance)
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, android_version):
        super().__init__(brand, model, storage)
        self.android_version = android_version
    
    def info(self):  # Polymorphism (overriding info method)
        print(f"{self.brand} {self.model} (Android {self.android_version}), Storage: {self.storage}GB")
    
    def install_app(self, app_name):
        print(f"Installing {app_name} on {self.brand} {self.model}...")


# Creating Objects
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone2 = AndroidPhone("Samsung", "Galaxy S23", 128, "13")

# Using Methods
phone1.info()
phone1.call("+123456789")

phone2.info()  # Overridden method in subclass
phone2.call("+987654321")
phone2.install_app("WhatsApp")
