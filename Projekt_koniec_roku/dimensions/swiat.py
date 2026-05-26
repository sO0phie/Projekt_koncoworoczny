import random
from kod import funkcje
from kod.statystyki import hero
import time
from dimensions import pieklo
from dimensions import end

wioska_found = False
wioska = None
working_portal = False
portal = None
nether_active = False
nether = None
stronghold_found = False
biblioteka_found = False
ender_portal_found = False
ender_portal_activated = False
end_active = False

loot_after_trade = ["mikstura siły", "złoto", "obsydian", "krzesiwo", "perła", "jabłko", "tort", "chleb", "barszcz", "jagoda"]
shopping_items = ["złote jabłko", "mikstura zdrowia", "perła", "płomienny patyk", "żelazny miecz", "diamentowy miecz"]
loot_in_library = ["złote jabłko","jabłko","mikstura zdrowia", "chleb"]
loot_in_mlyn = ["jabłko", "tort", "chleb", "barszcz", "jagoda", "złote jabłko"]
loot_in_wieza = ["kość", "perła", "płomienny patyk", "obsydian", "krzesiwo", "mikstura siły", "mikstura zdrowia"]
loot_in_studnia = ["kość", "perła", "płomienny patyk", "obsydian", "krzesiwo"]
loot_in_domki = ["złote jabłko","jabłko","mikstura zdrowia", "chleb", "perła", "tort", "barszcz", "jagoda"]

class Przyjazny_mob:
    def __init__(self):
        self.hp = random.randint(4, 8)
        self.xp = random.randint(1, 4)

class Kurczak(Przyjazny_mob):
    def __init__(self):
        super().__init__()
        self.name = "kurczak"
        self.loot = "kurczak"

class Krowa(Przyjazny_mob):
    def __init__(self):
        super().__init__()
        self.name = "krowa"
        self.loot = "wołowina"

class Swinka(Przyjazny_mob):
    def __init__(self):
        super().__init__()
        self.name = "świnka"
        self.loot = "wieprzowina"

class Owca(Przyjazny_mob):
    def __init__(self):
        super().__init__()
        self.name = "owca"
        self.loot = "baranina"

class Krolik(Przyjazny_mob):
    def __init__(self):
        super().__init__()
        self.name = "królik"
        self.loot = "mięso z królika"

class Silverfish(pieklo.Wrogi_mob):
    def __init__(self, name, atak, mob_hp, loot):
        super().__init__(name, atak, mob_hp, loot)

class Miecz:
    def __init__(self, name, atk):
        self.name = name
        self.atak = atk

class Budynek:
    def __init__(self, name):
        self.name = name

class Blacksmith(Budynek):
    def __init__(self):
        super().__init__("kuznia")
    def zakup(self):
        print("Weszłeś do kuzni, tutaj możesz kupić miecz który zwiększy twój atak ")
        inp = input("Czy chcesz coś kupić? ")
        if inp == "tak":
            inp = input("Drewniany miecz - zwiększa atak o 1 , Kamienny miecz - zwiększa atak o 4 , Żelazny miecz - zwiększa atak o 8 , Diamentowy miecz - zwiększa atak o 12 ")
            if inp == "drewniany miecz":
                check = funkcje.if_miecz(5, "drewniany miecz") 
                if check == True:
                    wooden_sword = Miecz("drewniany miecz", 1)
                    hero["atk"] += wooden_sword.atak
                    hero["inventory"].append(wooden_sword.name)
            elif inp == "kamienny miecz":
                check = funkcje.if_miecz(15, "kamienny miecz")
                if check == True:
                    stone_sword = Miecz("kamienny miecz", 4)
                    hero["atk"] += stone_sword.atak
                    hero["inventory"].append(stone_sword.name)
            elif inp == "żelazny miecz":
                check = funkcje.if_miecz(30, "żelazny miecz") 
                if check == True:
                    iron_sword = Miecz("żelazny miecz", 8)
                    hero["atk"] += iron_sword.atak
                    hero["inventory"].append(iron_sword.name)
            elif inp == "diamentowy miecz":
                check = funkcje.if_miecz(60, "diamentowy miecz") 
                if check == True:
                    diamond_sword = Miecz("diamentowy miecz", 12)
                    hero["atk"] += diamond_sword.atak
                    hero["inventory"].append(diamond_sword.name)
        else:
            print("Wychodzisz z kuzni")

class Market(Budynek):
    def __init__(self):
        super().__init__("rynek")
    def usability(self):
        inp = input("Witaj na rynku, tutaj możesz zamienić zdobyty łup na inne przedmioty lub go sprzedać, h - handel, s - sprzedaż, sh - sklep ")
        if inp == "h":
            funkcje.trade(hero["inventory"],loot_after_trade[random.randint(0, len(loot_after_trade) - 1)] )
        elif inp == "s":
            funkcje.sell(hero["inventory"])
        elif inp == "sh":
            funkcje.shopping(hero["monety"], hero["inventory"], shopping_items)
        else:
            print("Wpisano niepoprawną komendę")

class Mlyn(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def use(self, inventory):
        inp = input("Weszłeś do młynu, tutaj możesz znalezć skrzynki z jedzeniem, bądz kupić pożywienie. s - szukanie skrzynek, k - kupić jedzenie ")
        if inp == "s":
            chance = random.randint(1, 2)
            if chance == 2:
                time.sleep(1)
                found_loot = random.randint(0, len(loot_in_mlyn) - 1)
                inventory.append(loot_in_mlyn[found_loot])
                print(f"Udało ci się znalezć {loot_in_mlyn[found_loot]}!")
            else:
                time.sleep(1)
                print("Nie udało ci się znalezć ukrytych skrzyń")
        elif inp == "k":
            price = random.randint(10, 50)
            print("Wchodzisz do małego sklepiku z jedzeniem")
            inp = input(f'Asortyment sklepiku: {loot_in_mlyn} . Co chcesz kupić? ')
            if inp in loot_in_mlyn:
                decision = input(f'{inp} kosztuje {price} monet, czy chcesz go kupić ')
                if hero["monety"] >= price:
                    if decision == "tak":
                        hero["monety"] -= price
                        inventory.append(inp)
                        loot_in_mlyn.remove(inp)
                        print(f"Transakcja zakończona pomyślnie!")
                    else:
                        print("Transakcja anulowana")
                else:
                    print("Nie masz wystarczającej ilości monet")
            else:
                print("Taka rzecz nie jest jeszcze sprzedawana w sklepie!")
        else:
            print("Wpisano niepoprawną komendę")

class Wieża(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def use(self):
        print("=="*50)
        print("Weszłeś do wieży, tutaj możesz znaleźć cenne przedmioty, bądź spotkać wrogiego moba!")
        event_choice = random.randint(1, 3)
        time.sleep(1)
        if event_choice == 1:
            znalezione = funkcje.spawn_chance(Silverfish)
            if znalezione:
                funkcje.walka_z_mobem(znalezione, znalezione[0].xp, znalezione[0].loot, "silverfish")
        elif event_choice == 2:
            found_loot = random.randint(0, len(loot_in_wieza) - 1)
            hero["inventory"].append(loot_in_wieza[found_loot])
            print(f"Udało ci się znalezć {loot_in_wieza[found_loot]}!")
        else:
            print("Wieża jest pusta...")

class Studnia(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def use(self):
        inp = input("Twoją uwagę przykuwa stara studnia, czy chcesz się do niej zbliżyć? ")
        if inp == "tak":
            event_choice = random.randint(1, 3)
            time.sleep(1)
            if event_choice == 1:
                znalezione = funkcje.spawn_chance(Silverfish)
                if znalezione:
                    funkcje.walka_z_mobem(znalezione, znalezione[0].xp, znalezione[0].loot, "silverfish")
            elif event_choice == 2:
                found_loot = random.randint(0, len(loot_in_studnia) - 1)
                hero["inventory"].append(loot_in_studnia[found_loot])
                print(f"Udało ci się znalezć {loot_in_studnia[found_loot]}!")
            else:
                print("Studnia jest pusta...")
        else:
            print("Odchodzisz od studni...")

class Domki(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def use(self):
        print("Weszłeś do domku, tutaj możesz odpocząć i zregenerować swoje zdrowie lub znaleźć coś cennego!")
        inp = input("o - odpoczynek, s - szukanie skrzynek ")
        if inp == "o":
            heal_amount = random.randint(5, 15)
            hero["hp"] += heal_amount
            print(f"Odpoczywasz w domku i regenerujesz {heal_amount} hp. Masz teraz {hero['hp']} hp.")
        elif inp == "s":
            event_choice = random.randint(1, 3)
            if event_choice == 3:
                found_loot = random.randint(0, len(loot_in_domki) - 1)
                hero["inventory"].append(loot_in_domki[found_loot])
                print(f"Udało ci się znalezć {loot_in_domki[found_loot]}!")
            else:
                print("Nie udało ci się nic znalezć")
        else:
            print("Wpisano niepoprawną komendę")

class Village():
    def __init__(self, name, kuznia:Blacksmith, rynek:Market, mlyn:Mlyn, wieza:Wieża, studnia:Studnia, domki:Domki):
        self.name = name
        self.kuznia = kuznia
        self.rynek = rynek
        self.mlyn = mlyn
        self.wieza = wieza
        self.studnia = studnia
        self.domki = domki
    def use(self):
        print("=="*50)
        print("Znalazłeś wioskę, tutaj możesz handlować z lokalnymi mieszkańcami oraz zdobyć potrzebne materiały ")
        time.sleep(1)
        inp = input("Gdzie chcesz pójść? k - kuznia, r - rynek, m - młyn, w - wieża, s - studnia, d - domki ")
        if inp == "k":
            self.kuznia.zakup()
        elif inp == "r":
            self.rynek.usability()
        elif inp == "m":
            self.mlyn.use(hero["inventory"])
        elif inp == "w":    
            self.wieza.use()
        elif inp == "s":
            self.studnia.use()
        elif inp == "d":
            self.domki.use()
        else:
            print("Wpisano niepoprawną komendę")

class Zniszczony_portal(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def portal(self):
        if funkcje.odbudowa(hero["inventory"], hero["xp"]) == True:
            global working_portal
            working_portal = True
            global portal
            portal = self
    def functionable(self):
        inp = input("Czy chcesz przejść przez portal? ")
        if inp == "tak":
            print("Przekraczasz portal i trafiasz do nowego świata...")
            global nether_active
            nether_active = True
            global nether
            nether = self
            while pieklo.nether() == True and nether_active == True:
                pieklo.nether()
            print("Wychodzisz z netheru! ")
        else:
            print("Pozostajesz przy portalu.")

class Biblioteka(Budynek):
    def __init__(self, name):
        super().__init__(name)
    def use(self, chance, inventory) -> bool:
        print("=="*50)
        print("Witaj w bibliotece, oprócz zakurzonych książek możesz znalezć tutaj ukryte skrzynie z cennymi surowcami!")
        inp = input("a - przeszukanie biblioteki, e - wyjście z biblioteki ")
        if inp == "e":
            print("Wychodzisz z biblioteki")
            print("=="*50)
            return False
        elif inp == "a":
            if chance == 2:
                time.sleep(1)
                found_loot = random.randint(0, len(loot_in_library) - 1)
                inventory.append(loot_in_library[found_loot])
                print(f"Udało ci się znalezć {loot_in_library[found_loot]}!")
            else:
                time.sleep(1)
                print("Nie udało ci się znalezć ukrytych skrzyń")
        else:
            print("Niepoprawna komenda")
        return True
        
class End_portal:
    def __init__(self, name):
        self.name = name
    def found(self) -> bool:
        print("==="*40)
        print("Znalazłeś portal do end'u! Żeby móc przenieść się do end'u musisz aktywować portal! ")
        return True
    def aktywacja(self, blaze_stick, needed_blaze, ender_pearl, needed_pearl) -> bool:
        global ender_portal_activated
        if ender_pearl >= needed_pearl and blaze_stick >= needed_blaze:
            inp = input("Możesz aktywować portal! Czy chcesz aktywować portal?")
            if inp == "tak":
                print("Udało ci się aktywować portal! Teraz możesz się przenieść do end'u i zwyciężyć smoka!")
                ender_portal_activated = True
                return True
            elif inp == "nie":
                print("Odchodzisz od portalu...")
            else:
                print("Niepoprawna komenda!")
        else:
            print("Nie masz wystarczającej ilości przedmiotów potrzebnych do aktywacji portalu!")
        return False
    def functionable(self):
        inp = input("Czy chcesz przejść przez portal? ")
        if inp == "tak":
            print("Przekraczasz portal i trafiasz do endu...")
            global end_active
            end_active = True
        else:
            print("Pozostajesz przy portalu.")

class Stronghold:
    def __init__(self, name, biblioteka:Biblioteka, ender_portal:End_portal):
        self.name = name
        self.biblioteka = biblioteka
        self.ender_portal = ender_portal
    def in_stronghold(self, biblioteka, ender_portal) -> bool:
        global biblioteka_found, ender_portal_found, end_active
        print("Weszłeś do strongholdu, teraz twoim zadaniem jesr znalezienie portalu który przemieści cie do innego świata gdzie pokonasz smoka!")
        if biblioteka_found == True and ender_portal_found == True:
            inp = input("Gdzie chcesz pójść? Iść p - prosto, l - lewo, pr - prawo, b - biblioteka, pe - ender portal, e - wyjście z strongholdu ")
        elif biblioteka_found == True:
            inp = input("Gdzie chcesz pójść? Iść p - prosto, l - lewo, pr - prawo, b - biblioteka, e - wyjście z strongholdu ")
        elif ender_portal_found == True:
            inp = input("Gdzie chcesz pójść? Iść p - prosto, l - lewo, pr - prawo, pe - ender portal, e - wyjście z strongholdu ")
        else:
            inp = input("Gdzie chcesz pójść? Iść p - prosto, l - lewo, pr - prawo, e - wyjście z strongholdu ")
        if inp == "e":
            return False
        elif inp == "p" or inp == "l" or inp == "pr":
            event_choice = random.randint(1, 5)
            if event_choice == 1:
                biblioteka.use(random.randint(1, 3), hero['inventory'])
                biblioteka_found = True
            elif event_choice == 3:
                funkcje.walka_z_mobem(Silverfish, "Silverfish", 4, "kość", 2)
            elif event_choice == 5:
                ender_portal.found()
                ender_portal_found = True
            else:
                print("Dalej błądzisz po długich korytarzach strongholdu...")
        elif inp == "b":
            if biblioteka_found == True and biblioteka.use(random.randint(1, 3), hero['inventory']) == True:
                while biblioteka.use(random.randint(1, 3), hero['inventory']) == True:
                    biblioteka.use(random.randint(1, 3), hero['inventory'])
        elif inp == "pe":
            if ender_portal_activated == False:
                while ender_portal.aktywacja(hero["inventory"].count("płomienny patyk"), pieklo.blaze_stick, hero["inventory"].count("perła"), pieklo.ender_pearl) == False:
                    ender_portal.aktywacja(hero["inventory"].count("płomienny patyk"), pieklo.blaze_stick, hero["inventory"].count("perła"), pieklo.ender_pearl)
            else:
                inp = input("Portal jest aktywowany, czy chcesz przejść przez portal? ")
                if inp == "tak":
                    end_active = True
                    end.the_end()
                    print("Wychodzisz z endu...")
                elif inp == "nie":
                    print("Pozostajesz przy portalu")
                else:
                    print("Wpisano niepoprawną komendę!")
                pass
        return True

def swiat():
    event_choice = random.randint(1, 12)
    if event_choice == 1:
        znalezione = funkcje.spawn_chance(Kurczak)
        if znalezione:
            funkcje.polowanie(znalezione, znalezione[0].xp, znalezione[0].loot, "kurczak")
    elif event_choice == 3:
        znalezione = funkcje.spawn_chance(Krowa)
        if znalezione:
            funkcje.polowanie(znalezione, znalezione[0].xp, znalezione[0].loot, "krowa")
    elif event_choice == 4:
        znalezione = funkcje.spawn_chance(Owca)
        if znalezione:
            funkcje.polowanie(znalezione, znalezione[0].xp, znalezione[0].loot, "owca")
    elif event_choice == 6:
        znalezione = funkcje.spawn_chance(Swinka)
        if znalezione:
            funkcje.polowanie(znalezione, znalezione[0].xp, znalezione[0].loot, "świnka")
    elif event_choice == 7:
        znalezione = funkcje.spawn_chance(Krolik)
        if znalezione:
            funkcje.polowanie(znalezione, znalezione[0].xp, znalezione[0].loot, "królik")
    elif event_choice == 5:
        global wioska_found
        wioska_found = True
        global wioska
        k = Blacksmith()
        r = Market()
        m = Mlyn("młyn")
        w = Wieża("wieża")
        s = Studnia("studnia")
        d = Domki("domki")
        wioska = Village("wioska", k, r, m, w, s, d)
        wioska.use()
    elif event_choice == 9:
        nether_portal = Zniszczony_portal("portal")
        nether_portal.portal()
    else:
        print("Nic nie widać na drodze")