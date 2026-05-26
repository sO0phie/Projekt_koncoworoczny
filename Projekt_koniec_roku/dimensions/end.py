import time
import random
from kod.statystyki import hero
from dimensions import swiat
from kod import funkcje

ender_crystals = 5
smok_defeated = False

class Ender_crystal:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    def niszczenie(self) -> bool:
        inp = input("Zbliżyłeś się do kryształu, czy chcesz go zniszczyć? ")
        if inp != "tak":
            print("Odchodzisz od kryształu...")
            return False
        self.hp -= hero['atk']
        time.sleep(1)
        if self.hp > 0:
            print(f"Zaatakowałeś kryształ. Pozostało mu {self.hp} hp.")
            return True
        print("Zniszczyłeś kryształ!")
        return False

class Ender_dragon:
    def __init__(self, name, hp, atk):
        self.name = name
        self.hp = hp
        self.atk = atk
    def bitwa(self, hp, atk):
        global smok_defeated
        print("Rozpoczynasz walkę ze smokiem endu!")
        time.sleep(1)
        while hp > 0 and hero['hp'] > 0:
            action = input("Co chcesz zrobić? a - atak, h - heal ")
            if action == "a":
                hp -= hero['atk']
                print(f"Zaatakowałeś smoka endu. Pozostało mu {hp} hp.")
            elif action == "h":
                funkcje.add_health(hero["inventory"])
            else:
                print("Niepoprawna komenda. Spróbuj jeszcze raz.")
            if hp > 0:
                hero['hp'] -= atk
                print(f"Smok endu zaatakował cię z powrotem! Masz teraz {hero['hp']} hp.")
        if hp <= 0:
            print("Pokonałeś smoka endu! Gratulacje, wygrałeś grę!")
            smok_defeated = True
        else:
            print("Nie zostało tobie życia, koniec gry!")

def the_end() -> bool:
    global ender_crystals, smok_defeated
    ender_crystals = 5
    print("===" * 50)
    print("Weszłeś do end'u, przed tobą ostatni wróg, największy i najsilniejszy - smok endu. Musisz go pokonać by wygrać grę!")
    time.sleep(2)
    while hero['hp'] > 0 and swiat.end_active and ender_crystals > 0:
        print(f"Przed tobą {ender_crystals} wież, na których znajdują się kryształy, które leczą smoka endu. Musisz je zniszczyć by później pokonać smoka!")
        time.sleep(1)
        action = input("Gdzie chcesz się kierować? Iść p - prosto, l - lewo, pr - prawo ")
        if action != "p" and action != "l" and action != "pr":
            print("Niepoprawna komenda. Spróbuj jeszcze raz.")
        steps = random.randint(1, 7)
        if steps <= 3:
            print("Idziesz w kierunku kryształu...")
        crystal = Ender_crystal("kryształ", random.randint(10, 20))
        print("Znalazłeś kryształ! Czas go zniszczyć.")
        while crystal.hp > 0 and hero['hp'] > 0:
            continue_attack = crystal.niszczenie()
            if not continue_attack:
                if crystal.hp <= 0:
                    ender_crystals -= 1
                    time.sleep(1)
                    if ender_crystals > 0:
                        print(f"Pozostało jeszcze {ender_crystals} kryształów do zniszczenia.")
                    else:
                        print("Zniszczyłeś wszystkie kryształy w endzie!")
                    print("===" * 30)
                else:
                    print("Odchodzisz i wracasz dalej...")
                break

    if ender_crystals <= 0 and hero['hp'] > 0:
        print("Smok endu nie może już się regenerować. Możesz teraz go zaatakować!")
        dragon = Ender_dragon("smok endu", 100, 10)
        dragon.bitwa(dragon.hp, dragon.atk)

    if smok_defeated == True:
        print("===" * 50)
        print("Na nibie pojawia się jasne fioletowe światło....")
        time.sleep(1)
        print("Gratulacje, pokonałeś smoka endu!")
        time.sleep(2)
        print("Wchodzisz do portalu....")
        time.sleep(1)
        print("Gratulacje! Przeszłeś grę do końca! Teraz możesz cieszyć się swoim zwycięstwem i odpocząć po tej długiej przygodzie!")
        time.sleep(1)
        print("Dziękuję za grę, mam nadzieję że ci się podobała!")
        print("===" * 50)
        
    if hero['hp'] <= 0:
        print("Nie zostało tobie życia, koniec gry!")
        swiat.end_active = False
        return False

    return False