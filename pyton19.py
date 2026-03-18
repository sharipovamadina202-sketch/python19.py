#class Telefon: 
  #nomi = 'Samsung'
  #model = 's25'
  #xotira = 128
    
#tel1 = Telefon()
#tel2 = Telefon()

class Telefon:
    def __init__(self,nomi,model,xotira):
        self.nomi = nomi
        self.model = model
        self.xotira = xotira
        
tel1 = Telefon("Samsung", "S25",128)
tel2 = Telefon("Iphone", "16 pro",256)


print(tel1.nomi)
print(tel2.nomi)





