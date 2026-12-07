
import en_modul
import random


#karaktärer


class Karaktar :
    def __init__(self,namn,hp, luck, styrka , xp ):
        self.namn = namn
        self.hp = hp
        self.luck = luck
        self.styrka = styrka
        self.xp = xp
        #de du kjan välja från
        self.inventory = []
        #den som ökar skada
        self.hand = []
        
    def print_character(self):
        print(f"{self.namn} hp: {self.hp} luck: {self.luck} styrka: {self.styrka} xp :{self.xp} ")

    def show_inventory(self) :
        for index, vapen in enumerate(self.inventory):
            print(f"{index + 1}. du har {vapen.namn} som gör {self.styrka*vapen.multiplyer} damage ")
        
        while True :
            try:
                val = int(input("""
                Vill du lägga ett vapen i din hand?
                Tryck 1 för ja
                Tryck 2 för nej
            """))
            except :
                ("Skriv bara siffror")

            if val < 1 or val > 2:
                print("ditt tal är utanför 1-2 ")
                continue

            elif val == 1 :
                if len(self.hand) > 0 :
                    from_hand = self.hand.pop()
                    self.inventory.append(from_hand)

                for index, vapen in enumerate(self.inventory):
                    print(f"{index + 1}. du har {vapen.namn} som tar {self.styrka*vapen.multiplyer} damage ")
                    try :
                        val = int(input(f"Tryck vapnets siffra för att lägga det i inventoryt"))

                    except :
                        print("Du kan bara skriva med siffror")
                        continue
                    
                    self.hand.append(self.inventory[val-1])

                print(f"Du har nu {self.hand[0].namn} i handen.")
                break
            elif val == 2:
                print(" du har valt att inte lägga något i handen kom ihåg att det bara är bra!!!")
                break

            
        
        
    
    def Lägg_till_i_inventory(self,sak):
        self.inventory.append(sak)



class Vapen :
    def __init__(self,namn,multiplyer,användningar) :
        self.namn = namn
        self.multiplyer = multiplyer
        self.användningar = användningar
    

def xp_ett (Karaktar):
    Karaktar.xp += 1
    print("du fick ett xp !!!")






Lucky = Karaktar("Nazrull", 100 , 0.7 , 10 , 0)
Surviver = Karaktar("Liza", 120 , 0.5 , 10 , 0)
Damage = Karaktar ("Jeffi", 100 , 0.5 , 14 , 0)
#lista med karaktärerna för att kunna printa ut dem i starten
charachters = [Lucky, Surviver, Damage]
charachter_vald = []

kniv = Vapen("Köks kniv", 1.2 ,0 )





kniv = Vapen("Köks kniv", 1.2 ,0 )
tofla = Vapen("Rutten tofla", 1.05,0)
#ska bara kunna användas 5 gånger
ak = Vapen("Ak47", 2.5,0)
# ska bara kunna användas 1 gång
granat = Vapen("Granat",5,0)

def kista():
    print("Du hittade en kista välj ett vapen")
    import random
    slumpat_vapen = random.choice(vapen_kista)
    print(f"Du har hittat en {slumpat_vapen.namn}")
    while True :
        try:
            ta_upp_vapen = int(input(f"""
            Vill du ta upp {slumpat_vapen.namn} som ökar din Damage med {slumpat_vapen.multiplyer} och lägga de i ditt inventory ? 
            tryck 1 för ja, tryck 2 för nej :"""))
        except :
            print("Du kan bara skriva med siffror")
            continue
        #Ja
        if ta_upp_vapen == 1 :
            charachter_vald[0].Lägg_till_i_inventory(slumpat_vapen)
            vapen_kista.remove(slumpat_vapen)
            en_modul.konstpaus()
            charachter_vald[0].show_inventory()
            val_av_uppgift()
            break
        #Nej
        elif ta_upp_vapen == 2:
            print ("du lämnade vapent i kistan ? 🤌🤌")
            en_modul.konstpaus()
            charachter_vald[0].show_inventory()
            val_av_uppgift()
            break
        else :
            print("ditt tal är utanför 1-2")
            continue




vapen_kista = [kniv,kniv,tofla,tofla,tofla,ak]


class Fiende :
    def __init__(self, namn , hp , styrka):
        self.namn = namn
        self.hp = hp
        self.styrka = styrka

Numer1opp = Fiende( "Abdulahlrazim" , 28 , 3)
shottas = Fiende("Jordgubben" , 20 , 10)
Telefontillmammma = Fiende("Gunilla", 50 , 2)
jul = Fiende("Jultomten", 67 , 1)
epi = Fiende("Epstain" , 30 , 10)
diddi = Fiende(" P-diddi" , 5 ,20)
på_körd = Fiende ("Jennifer(fiat 500)" , 10 , 70)
jesus = Fiende ("Jesus krimus" , 47 , 19)
Teim = Fiende ("Misster Teim" , 64 , 13)
enhörning = Fiende ("Fluffig enhörning" , 12 , 41)
kvitto = Fiende ("Kvitto fårn ica" , 1 , 100)



fiender = [Numer1opp, shottas, Telefontillmammma, jul, epi, diddi , på_körd , jesus , Teim , enhörning , kvitto]        






def start_meny():
    en_modul.Rubrik()
    while True :
        start_svar = input("""
        Tryck 1 för att Starta Spel 
        Tryck 2 för att se Credits 
        Truck 3 för att Avsluta
        """)
        try :
            start_svar = int(start_svar)
        except :
            print("något gick fel")
            continue
        if start_svar == 1 :
            karaktar_val()
            en_modul.konstpaus
        elif start_svar == 2:
            en_modul.slow_type("Utvecklare: Filip Wångberg, Ludwig Arnesson och Svante Ek Löwenadler")
            en_modul.konstpaus
        elif start_svar == 3 :
            en_modul.slow_type("Du hoppade av taket och föll till döds😭😭😭")
            en_modul.konstpaus()
            en_modul.game_over()
            break
        else :
            print ("Ditt tal är inte mellan 1-3")
            continue
    
 
# skriver ut karaktärerna
        


def karaktar_val():
    en_modul.Karaktar_val_text()
    while True :
        for c in charachters :
            c.print_character()
           
        try:
            val = int(input("""
            Tryck 1 för att välja Nazrull 
            
            Tryck 2 för att välja Liza
            
            Tryck 3 För att välja Jeffi"""))
            
        except:
            print("skriv bara med bokstäver")
    
        
        if val == 1:
            charachter_vald.append(Lucky)
            print("Du har valt Nazrull")
            en_modul.konstpaus
            intro()
            break
        elif val == 2:
            charachter_vald.append(Surviver)
            print("Du har valt Liza")
            en_modul.konstpaus
            intro()
            break
            intro()
        elif val == 3:
            charachter_vald.append(Damage)
            print("Du har valt Jeffi")
            en_modul.konstpaus
            intro()
            break
        else :
            print("ditt tal är utanför 1-3")
            continue

  

def intro():
    en_modul.slow_type("Du har vaknat upp på taket av faliga hustak 3 i Fregatten, du minns inte hur du hamnade här")
    en_modul.konstpaus
    kista()
    

def val_av_uppgift():
    en_modul.slow_type("Du ser några dörrar i distansen. Vad vill du göra?")
    while True:
        try:  
            val = int(input(""" 
            1.inventory
            2.Gå till dörrarna
            3. Avsluta
            """))
        
        except :
            print("Du kan bara svara med siffror")
            continue
        if val == 1 :
            print("Du har valt att se inventory")
            en_modul.konstpaus
            global charachter_vald
            charachter_vald[0].show_inventory()
            break
        elif val == 2 :
            print("Du har valt att gå till dörrarna")
            en_modul.konstpaus
            door()
            break
        elif val == 3 :
            en_modul.slow_type("Du hoppade av taket och föll till döds😭😭😭")
            en_modul.konstpaus()
            en_modul.game_over()
            exit()
        else :
            print("Ditt tal är utanför 1-2")
            continue





def door():
    print("Du uppnår tre dörrar")
    while True :
        try :
            val = int(input("Vilken dörr väljer du? Dörr 1, 2 eller 3?"))
        except ValueError:
            print("Du måste skriva en siffra.")
            continue
        
        if val in [1, 2, 3]:
            print(f"Du går in i dörr nummer {val}.")
            fight()
        else:
            print("Du får bara väla 1, 2 eller 3.")

            




def get_current_charachter() -> Karaktar:
    return charachter_vald[0]

def get_random_fiende ()-> Fiende :
    import random
    slumpad_fiende = random.choice(fiender)
    fiender.remove(slumpad_fiende)
    return slumpad_fiende




def fight():
    current_character = get_current_charachter()
    current_fiende = get_random_fiende()

    if current_fiende is None:
        return

    en_modul.slow_type(f"Du stöter på {current_fiende.namn}")

    while current_character.hp > 0 and current_fiende.hp > 0:

        print(f"{current_fiende.namn} har {current_fiende.hp} hp")
        print(f"Du har {current_character.hp} hp")
        print("Tryck 1 för att attackera och 2 för att fly.")

        try:
            val = int(input("Vad vill du göra? "))
        except ValueError:
            print("Du kan bara svara med siffror")
            continue

        if val == 1:
            skada = current_character.styrka

            if len(current_character.hand) > 0:
                vapen = current_character.hand[0]
                skada = int(skada * vapen.multiplyer)
                print(f"Du attackerade med {vapen.namn}")

            if random.random() < current_character.luck:
                skada = skada * 2
                print("Du gjorde en kritisk attack!")

            current_fiende.hp -= skada
            print(f"Du gjorde {skada} skada på {current_fiende.namn}!")

            if current_fiende.hp <= 0:
                print(f"Du besegrade {current_fiende.namn}")
                current_character.xp += 1
                print("Du fick en experience point!")
                kista()
                val_av_uppgift()

            current_character.hp -= current_fiende.styrka

            print(f"{current_fiende.namn} attackerar och gör {current_fiende.styrka} skada på dig!")

        elif val == 2:
            print("Du flydde")
            val_av_uppgift()

        else:
            print("Du måste skriva 1 eller 2")

    if current_character.hp <= 0:
        en_modul.game_over()


            
                
                
def slangitem():
    if len(self.inventory) > 5:
        print("Du bär på för mycket saker och behöver slänga ett föremål.")
        for i in self.inventory:
            print(i)
        val = input("Vad vill du kasta? ")
        for i in self.inventory:
            if val == i:
                return val
        
    

            
        
        
 
start_meny()




    

# slayer.inventory.append()
# print(slayer.hp)
# slayer.hp -= 0.1
# print(slayer.hp)









