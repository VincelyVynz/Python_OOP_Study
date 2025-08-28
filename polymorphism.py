class dog():
    def sound(self):
        return "bark"
    
class cat():
    def sound(self):
        return "meow"
    
for animal in (dog(), cat()):
    print(animal.sound())