class Company:
    companyName = "Heartiest Mind Technologies Pvt Ltd"

    def __init__(self,gst_no, address):
        self.gst_no = gst_no
        self.address = address

    def display_company_data(self):
        print(self.companyName)
        print(self.gst_no)
        print(self.address.city)
        print(self.address.state)

class Address:

    def __init__(self, city, state):
        self.city = city
        self.state = state


a = Address("Bengaluru", "Karnataka")
c = Company("SST23454ER23", a)
c.display_company_data()
c = None
c.display_company_data()