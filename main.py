class myclass():
    __privateVar = 27
    def __privMeth(self):
        print("I inside class myclass")
    def hello(self):
        print("private Variable value",myclass.__privateVar)
foo = myclass()
foo.hello()
#cant access private 
foo.__privMeth