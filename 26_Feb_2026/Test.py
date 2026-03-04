class Test:

    def display(self,data):
        print(data ** 2)

    def display(self, *args):
        for a in args:
            print(a+" ")

t = Test()
t.display(3)
t.display("3","3")
t.display("3","Welcome","to","India")