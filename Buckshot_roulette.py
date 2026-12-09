#When coding the dealer, make sure he doesn't use the magnifying glass when he already knows the current shell or shotgun[0]
'''
beer--
magnifying glass--
saw--
cuffs--
cigs--
adrenaline--
inverter--
phone--
medicine--
'''
import time
import random
from shotgun_possibilities import load_shotgun as load_shotgun
from string import ascii_uppercase as q
letters = list(q)

d_items_used = 0

def w():
    time.sleep(2)
shotgun = []



def p_item_removal(item):
    #if item not in p_inventory:
     #   quit('Something went wrong, tried to use item thats not in inventory.')
    for i in range(len(p_inventory)):
        if p_inventory[i] == item:
            p_inventory.pop(i)
            break
        
def d_item_removal(item):
    #if item not in d_inventory:
     #   quit('Something went wrong, tried to use item thats not in inventory.')
    for i in range(len(d_inventory)):
        if d_inventory[i] == item:
            d_inventory.pop(i)
            break
l = 'Live'
b = 'Blank'
d_knows_all = False
d_knows_current = False
item_list = ['Burner Phone', "Magnifying Glass", "Handcuffs", "Inverter", 'Can of Beer', 'Saw', 'Pack of Cigarettes', 'Expired Medicine Tablet', 'Adrenaline']
d_inventory = []
p_inventory = []
d_adr_inventory = []
def adr_inventory():
    global d_adr_inventory, d_inventory, p_inventory
    for i in d_inventory:
        d_adr_inventory.append(i)
    for i in p_inventory:
        d_adr_inventory.append(i)
p_health = 0
d_health = 0
max_health = 0
d_cuff_active = False
p_cuff_active = False
saw_active = False
turn = 3 # 1 is player, 2 is dealer

def get_health():
    global p_health, d_health, max_health
    max_health = (random.randint(0, 5000) % 5) + 2
    d_health = max_health
    p_health = max_health
    
#this is gonna ing suck. Coding dealer prediction bull
d_knows = []
l_amt = 0
b_amt = 0

def d_all():
    global d_knows_all, d_knows_current, l_amt, b_amt
    b_amt = 0
    l_amt = 0
    d_knows_polarity = []
    for i in shotgun:
        if i == l:
            l_amt += 1
        elif i == b:
            b_amt += 1
    for i in d_knows:
        if not d_knows == []:
            d_knows_polarity.append(shotgun[i])
    if d_knows_polarity.count(l) == l_amt:
        d_knows_all = True
    elif d_knows_polarity.count(b) == b_amt:
        d_knows_all = True
    else:
        d_knows_all = False
    d_knows.sort()
    if 0 in d_knows:
        d_knows_current = True
    elif d_knows_all:
        d_knows_current = True
    else:
        d_knows_current = False

def d_knowledge():
    global d_knows
    for i in d_knows:
        d_knows[d_knows.index(i)] -= 1
#         print(i)
    d_knows.sort()
    if not d_knows == []:
        if d_knows[0] == -1:
            del d_knows[0]
    d_all()
            
    

def p_magnify():
    print('You smash the magnifying glass and look in the chamber...\n')
    w()
    print('Current shell: ' + shotgun[0] + '\n')
    w()
    p_item_removal('Magnifying Glass')
    
def d_magnify():
    global d_knows, d_knows_current
    d_knows.append(0)
    d_knows.sort()
    d_knows_current = True
    print('The Dealer smashes a magnifying glass and looks in the chamber.\n')
    w()
    print('[The Dealer]: Very interesting...\n')
    w()
    d_item_removal('Magnifying Glass')
    d_all()
        
def p_beer():
    print('You shotgun a can of beer....\n') #Pun intended
    w()
    print(f'You eject the shell, it was {shotgun.pop(0)}.\n')
    w()
    p_item_removal('Can of Beer')
    
def d_beer():
    print('The Dealer chugs a can of beer....\n') #Pun intended
    w()
    print(f'The Dealer ejects the shell, it was {shotgun.pop(0)}.\n')
    w()
    d_item_removal('Can of Beer')
    d_knowledge()
    
def p_inverter():
    print('You use the Inverter...\n')
    w()
    if shotgun[0] == b:
        shotgun[0] = l
        
    elif shotgun[0] == b:
        shotgun[0] = l
        
    p_item_removal('Inverter')
    
def d_inverter():
    print('The Dealer uses the Inverter...\n')
    w()
    if shotgun[0] == b:
        shotgun[0] = l
        
    elif shotgun[0] == b:
        shotgun[0] = l
        
    d_item_removal('Inverter')
    d_all()
    
def p_phone():
    print('You pick up a burner phone and dial the only contact in there.\n')
    time.sleep(3)
    
    if len(shotgun) <= 2:
        print('Mysterious Voice: Damn, tough luck.\n')
        w()
        
    else:
        phone_prediction = random.randint(0, 2000) % len(shotgun)
        if phone_prediction == 0:
            phoneprediction = -1
        print(f'Mysterious Voice: Shell number {phone_prediction+1}...')
        w()
        print(f'Mysterious Voice: {shotgun[phone_prediction]}\n')
        w()
    print('You snap the phone in half.\n')
    w()
    p_item_removal('Burner Phone')
    
def d_phone():
    print('The Dealer picks up a burner phone and dials an unknown number.\n')
    time.sleep(2)
    
    if len(shotgun) <= 2:
        print('[The Dealer]: ...\n')
        w()
        print('''Also shouldn't happen btw''')
        
    else:
        phone_prediction = random.randint(0, 2000) % len(shotgun)
        if phone_prediction == 0:
            phoneprediction = -1
        print(f'[The Dealer]: Very interesting...\n')
        w()
        
    print('The Dealer snaps the phone in half.\n')
    w()
    d_item_removal('Burner Phone')
    if phone_prediction not in d_knows:
        d_knows.append(phone_prediction)
        d_all()

def p_saw():
    global saw_active
    if not saw_active:
        print('You used the saw to cut the barrel off.\n')
        w()
        print("That's illegal in 5 states.\n")
        w()
        p_item_removal('Saw')
        saw_active = True
    elif saw_active:
        print('The shotgun is already cut.\n')
        w()
        
def d_saw():
    global saw_active
    if not saw_active:
        print('The Dealer grabs a saw to cut the barrel off.\n')
        w()
        print("It likely doesn't care about laws.\n")
        w()
        d_item_removal('Saw')
        saw_active = True
    elif saw_active:
        print('This should not happen, There is something wrong with the code that is making the dealer use a saw when the saw has already been used\n')
        w()
    
def p_cuff():
    global p_cuff_active
    if not p_cuff_active:
        print('The Dealer takes a pair of handcuffs from you and puts them on itself.\n')
        w()
        print("The Dealer's next turn will be skipped.\n")
        w()
        p_item_removal('Handcuffs')
        p_cuff_active = True
    elif p_cuff_active:
        print('The Dealer already has cuffs on itself\n')
        w()
        
def d_cuff():
    global d_cuff_active
    while not d_cuff_active:
        print('The Dealer takes a pair of handcuffs and puts them on you.\n')
        w()
        print("Your next turn will be skipped.\n")
        w()
        d_item_removal('Handcuffs')
        d_cuff_active = True
        
def p_cig():
    global p_health, d_health, max_health
    print('You smoke a cigarette...\n')
    w()
    if p_health == max_health:
        print('You are already at full health. Nothing happens.\n')
    elif p_health < max_health:
        print('You gain 1 health.\n')
        p_health += 1
    w()
    p_item_removal('Pack of Cigarettes')

def d_cig():
    global d_health, d_health, max_health
    print('The Dealer smokes a cigarette...\n')
    w()
    if d_health == max_health:
        print('This should not happen. The Dealer is trying to smoke at full health\n')
    elif d_health < max_health:
        print('The Dealer gains 1 health.\n')
        d_health += 1
    w()
    d_item_removal('Pack of Cigarettes')

def p_adrenaline():
    if len(p_inventory) >= 9:
        print("Don't get greedy now...\n")
        w()
    else:
        good = False
        for i in d_inventory:
            if i != 'Adrenaline':
                good = True
        if d_inventory == []:
            print('The Dealer has no items.\n')
            w()
        elif ('Adrenaline' in d_inventory) and (not good):
            print('The Dealer only has adrenaline. You may not take its adrenaline.\n')
            w()
        else:
            print("You pump yourself with adrenaline. You may take one of The Dealer's items.\n")
            w()
            choice_valid = False
            while not choice_valid:
                for i in d_inventory:
                    print(f'{letters[d_inventory.index(i)]}. {i}')
                print()
                choice = input().lower()
                if choice.upper() not in letters[0:len(d_inventory)]:
                    print('Not a valid choice. Try again.\n')
                    time.sleep(1)
                elif choice.upper() in letters[0:len(d_inventory)]:
                    if d_inventory[letters.index(choice.upper())] == "Adrenaline":
                        print('''You are not able to take The Dealer's adrenaline.''')
                    else:
                        p_inventory.append(d_inventory.pop(letters.index(choice.upper())))
                        if p_inventory[-1].startswith(('A','E', 'I', 'O', 'U')):
                            print(f'You took an {p_inventory[-1].lower()} from it.\n')#vowels
                        else:
                            print(f'You took a {p_inventory[-1].lower()} from it.\n')#not vowels
                            w()
                        p_item_usage(p_inventory[-1])
                        p_item_removal('Adrenaline')
                        choice_valid = True

def d_adrenaline(choice):
    if len(d_inventory) >= 9:
        print("Don't get greedy now...\n")
        w()
    else:
        good = False
        for i in p_inventory:
            if i != 'Adrenaline':
                good = True
        if p_inventory == []:
            print('This should not happen, the dealer is trying to use adenaline when you have nothing\n')
            w()
        elif ('Adrenaline' in p_inventory) and (not good):
            print('This should not happen, the dealer is trying to use adenaline when you only have adrenaline\n')
            w()
        else:
            print('The Dealer pumps itself with adrenaline. The Dealer will take one of your items.\n')
            w()
            choice_valid = False
            while not choice_valid:
                if choice not in p_inventory:
                    print('Dealer tried to make an invalid choice\n')
                    time.sleep(1)
                elif choice in p_inventory:
                    if choice == "Adrenaline":
                        print('This should not happen. Dealer is trying to take your adrenaline')
                    else:
                        d_inventory.append(p_inventory.pop(p_inventory.index(choice)))
                        if d_inventory[-1].startswith(('A','E', 'I', 'O', 'U')):
                            print(f'The Dealer took an {d_inventory[-1].lower()} from you.\n')#vowels
                            w()
                        else:
                            print(f'The Dealer took a {d_inventory[-1].lower()} from you.\n')#not vowels
                            w()
                        d_item_removal('Adrenaline')
                        d_item_usage(d_inventory[-1])
                    choice_valid = True
                    
def p_meds():
    global p_health, max_health
    print('You swallow a tablet of expired medicine.\n')
    w()
    damage = random.randint(0, 5000)
    if damage % 2 == 0:
        print('Unlucky, the medicine poisons you.\n')
        p_health -= 1
    elif damage % 2 == 1:
        if p_health == (max_health - 1):
            print('You lucked out and gained 1 health.\n')
            p_health += 1
        elif p_health < (max_health - 1):
            print('You lucked out and gained 2 health.\n')
            p_health += 2
        elif p_health == max_health:
            print('You are already at full health. Nothing happens\n')
    p_item_removal('Expired Medicine Tablet')
    w()

def d_meds():
    global d_health, max_health
    print('The Dealer swallows a tablet of expired medicine.\n')
    w()
    damage = random.randint(0, 5000)
    if d_health == 1:
        print('This should not happen. Dealer took medicine while at 1 health')
    if damage % 2 == 0:
        print('The Dealer gets poisoned and loses 1 health.\n')
        d_health -= 1
    elif damage % 2 == 1:
        if d_health == (max_health - 1):
            print('The Dealer gained 1 health.\n')
            d_health += 1
        elif d_health < (max_health - 1):
            print('The Dealer gained 2 health.\n')
            d_health += 2
        elif d_health == max_health:
            print('This should not happen. Dealer tried to take medicine at full health\n')
    d_item_removal('Expired Medicine Tablet')
    w()


def p_item_usage(ans):
    ans1 = item_list.index(ans)
    print()
    if ans1 == 0:
        p_phone()
    elif ans1 == 1:
        p_magnify()
    elif ans1 == 2:
        p_cuff()
    elif ans1 == 3:
        p_inverter()
    elif ans1 == 4:
        p_beer()
    elif ans1 == 5:
        p_saw()
    elif ans1 == 6:
        p_cig()
    elif ans1 == 7:
        p_meds()
    elif ans1 == 8:
        p_adrenaline()

def d_item_usage(ans):
    global d_items_used
    d_items_used += 1
    ans1 = item_list.index(ans)
    if ans1 == 0:
        d_phone()
    elif ans1 == 1:
        d_magnify()
    elif ans1 == 2:
        d_cuff()
    elif ans1 == 3:
        d_inverter()
    elif ans1 == 4:
        d_beer()
    elif ans1 == 5:
        d_saw()
    elif ans1 == 6:
        d_cig()
    elif ans1 == 7:
        d_meds()
    elif ans1 == 8:
        d_adrenaline()


def d_item_usage2(item):
    adr_inventory()
    if item in d_adr_inventory:
        print()
        if item in d_inventory:
            d_item_usage(item)
        else:
            if 'Adrenaline' in d_inventory:
                d_adrenaline(item)
    else:
        return False
    
            






def d_shoot():
    global p_health, d_health, turn, d_cuff_active, saw_active
    d_knowledge()
    p_turn_skip = False
    l_count = 0
    b_count = 0
    for i in shotgun:
        if i == l:
            l_count += 1
        elif i == b:
            b_count += 1
    shell_temp = shotgun.pop(0)
    if not (d_knows_current or d_knows_all):
        if l_count > b_count:
            if not saw_active:
                d_item_usage2('Saw')
            print('The Dealer points the shotgun at you.\n')
            w()
            if shell_temp == b:
                print('*Click*\n')
                w()
            elif shell_temp == l:
                print('*Boom*\n')
                w()
                if saw_active:
                    p_health -= 2
                    print('You lose 2 health.\n')
                    saw_active = False
                elif not saw_active:
                    p_health -= 1
                    print('You lose 1 health.\n')
            
        elif b_count > l_count:
            print('The Dealer points the shotgun at itself.\n')
            w()
            if shell_temp == b:
                print('*Click*\n')
                w()
                print('Your turn is skipped.\n')
                w()
                p_turn_skip = True
            elif shell_temp == l:
                print('*Boom*\n')
                w()
                print('The Dealer loses 1 health.\n')
                d_health -= 1
        elif b_count == l_count:
            d_decision = (random.randint(0,999)) % 2
            if d_decision == 0:
                if not saw_active:
                    d_item_usage2('Saw')
                print('The Dealer points the shotgun at you.\n')
                w()
                if shell_temp == b:
                    print('*Click*\n')
                    w()
                elif shell_temp == l:
                    print('*Boom*\n')
                    w()
                    if saw_active:
                        p_health -= 2
                        print('You lose 2 health.\n')
                        saw_active = False
                    elif not saw_active:
                        p_health -= 1
                        print('You lose 2 health.\n')
            if d_decision == 1:
                print('The Dealer points the shotgun at itself.\n')
                w()
                if shell_temp == b:
                    print('*Click*\n')
                    w()
                    print('Your turn is skipped.\n')
                    w()
                    p_turn_skip = True
                elif shell_temp == l:
                    print('*Boom*\n')
                    w()
                    print('The Dealer loses 1 health.\n')
                    d_health -= 1
    
    elif d_knows_all or d_knows_current:
        if shell_temp == l:
            if not saw_active:
                d_item_usage2('Saw')
            print('The Dealer points the shotgun at you.\n')
            w()
            print('*Boom*\n')
            w()
            if saw_active:
                p_health -= 2
                print('You lose 2 health.\n')
                w()
                saw_active = False
            else:
                p_health -= 1
                print('You lose 1 health.\n')
                w()
        elif shell_temp == b:
            print('The Dealer points the shotgun at itself.\n')
            w()
            p_turn_skip = True
    
    d_knowledge()
    
    saw_active = False
    
    if shotgun == []:
        if (d_health <= 0) or (p_health <= 0):
            turn = 4
        else:
            turn = 0
                
    elif p_turn_skip:
        p_turn_skip = False
    
    elif d_cuff_active and (not p_turn_skip):
        d_cuff_active = False
        
    elif (not d_cuff_active) and (not p_turn_skip):
        turn = 1



#time to code the dealer
def dealer():
    global turn, d_cuff_active, p_cuff_active, l, b, shotgun, d_items_used
    if shotgun == []:
            turn = 0
    while turn == 2:
        d_items_used = 0
        d_all()
        #Healing items
        while d_health < max_health:
            #Cigs
            d_item_usage2('Pack of Cigarettes')
            #Meds
            if 'Pack of Cigarettes' not in d_adr_inventory: #meds is an exception to the item_usage2 thing
                if d_health == 1:
                    break
                else:
                    temp_health = d_item_usage2('Expired Medicine Tablet')
            if not temp_health:
                break
                
#                 if 'Expired Medicine Tablet' in d_adr_inventory:
#                     if 'Expired Medicine Tablet' not in d_inventory:
#                         if 'Adrenaline' in d_inventory:
#                             if d_health == 1:
#                                 break
#                             elif d_health > 1:
#                                 d_adrenaline('Expired Medicine Tablet')
#                         elif 'Adrenaline' not in d_inventory:
#                             break
#                     elif 'Expired Medicine Tablet' in d_inventory:
#                         if d_health == 1:
#                             break
#                         elif d_health > 1:
#                             d_item_usage('Expired Medicine Tablet')
#                 else:
#                     break
        #Revealing items
        while not d_knows_current:
            
            a = d_item_usage2('Magnifying Glass')
            
            b = d_item_usage2('Can of Beer')
            
            if not (a or b):
                break
        
        if shotgun != []:
            if ('Inverter' in d_adr_inventory) and (d_knows_current) and (shotgun[0] == b):
                d_item_usage2('Inverter')
            
        while (d_knows_current) and (('Inverter' not in d_inventory) or ((('Inverter' not in d_adr_inventory) and ('Adrenaline' not in d_inventory)))):
            if shotgun != []:
                if shotgun[0] == b:
                    if 'Can of Beer' in d_adr_inventory:
                        d_item_usage2('Can of Beer')
                    else:
                        break
                else:
                    break
            else:
                break
        while ('Burner Phone' in d_inventory) or (('Burner Phone' in d_adr_inventory) and ('Adrenaline') in d_inventory):
            if len(shotgun) < 3:
                break
            else:
                d_item_usage2('Burner Phone')
        
        #misc items
        if shotgun != []:
            if (d_knows_current and (shotgun[0] == l) and (not saw_active)):
                d_item_usage2('Saw')
            
        
        if ('Handcuffs' in d_inventory) and (not d_cuff_active):
            d_item_usage2('Handcuffs')
        
            
        if shotgun == []:
            turn = 0
            d_cuff_active = False
            
        if d_adr_inventory == []:
            break
        
        if d_items_used > 0:
            if shotgun == []:
                turn = 0
            else:
                continue
        else:
            d_shoot()

def p_shoot():
    global p_cuff_active, saw_active, p_health, d_health, turn
    d_turn_skip = False
    print('\n')
    d_knowledge()
    shell_temp = shotgun.pop(0)
    choice = True
    while choice:
        answer = input('''
Do you want to:

A. Shoot The Dealer?
B. Shoot Yourself?
    ''').lower()
        print()
        if answer == 'a':
            print('You point the gun at The Dealer.\n')
            w()
            if shell_temp == l:
                print('*Boom*\n')
                w()
                if saw_active:
                    print('The Dealer loses 2 health.\n')
                    w()
                    d_health -= 2
                else:
                    print('The Dealer loses 1 health.\n')
                    w()
                    d_health -= 1
            elif shell_temp == b:
                print('*Click*\n')
                w()
            choice = False
        elif answer == 'b':
            print('You point the gun at yourself.\n')
            w()
            if shell_temp == l:
                print('*Boom*\n')
                w()
                if saw_active:
                    print('You lose 2 health.\n')
                    w()
                    p_health -= 2
                else:
                    print('You lose 1 health.\n')
                    w()
                    p_health -= 1
            elif shell_temp == b:
                print('*Click*\n')
                w()
                print("You skip The Dealer's turn.")
                w()
                d_turn_skip = True
            choice = False
        else:
            print('Not an Option\n')
            w()
            print('')
    saw_active = False
    
    if shotgun == []:
        if (d_health <= 0) or (p_health <= 0):
            turn = 4
        else:
            turn = 0
    
    elif d_turn_skip:
        turn = 1
    elif p_cuff_active:
        turn = 1
        p_cuff_active = False
    else:
        turn = 2
    


def player():
    global turn, d_cuff_active, p_cuff_active, shotgun, d_inventory, p_inventory
    if shotgun == []:
        turn = 0
    while turn == 1:
        print('''\nIt's your turn. What would you like to do?''')
        answer1 = input('''
A. Use the Shotgun
B. Check Health
C. Check Dealer's items
D. Use An Item
''').lower()
        if answer1 == 'a':
            p_shoot()
        elif answer1 == 'b':
            print(f'\nThe Dealer has {d_health} health.\nYou have {p_health} health.\n')
        elif answer1 == 'c':
            print('\n')
            if d_inventory != []:
                print('The Dealer has:\n')
                w()
                for i in d_inventory:
                    print(i)
            else:
                print('The Dealer has no items.\n')
        elif answer1 == 'debug':
            print(shotgun)
            print()
            print(p_health, d_health)
        elif answer1 == 'set shotgun':
            shell_choosing = True #debug thing here
            while shell_choosing:
                shell = input()
                if shell == 'clear':
                    d_inventory = []
                if shell == 'done':
                    shell_choosing = False
                else:
                    shotgun.append(shell)
        elif answer1 == 'give dealer item':
            item_choosing = True
            while item_choosing:
                item = input()
                if item == 'clear':
                    d_inventory = []
                if item == 'done':
                    item_choosing = False
                else:
                    d_inventory.append(item)
        elif answer1 == 'give me item':
            item_choosing = True
            while item_choosing:
                item = input()
                if item == 'clear':
                    p_inventory = []
                if item == 'done':
                    item_choosing = False
                else:
                    p_inventory.append(item)
        elif answer1 == 'd':
            print('\n')
            if p_inventory != []:
                picking_item = True
                while picking_item:
                    print('Pick your item:\n\n')
                    w()
                    letter_index = 0
                    for i in p_inventory:
                        print(f'{letters[letter_index]}. {i}')
                        letter_index += 1
                    print(f'\n\033[1m{letters[letter_index]}. BACK TO CHOICES\033[0m\n')
                    choice = input().upper()
#                     print(letter_index)
#                     print(letters[letter_index])
#                     print(letters[0: letter_index + 1])
                    if choice in letters[0: letter_index + 1]:
                        if choice == letters[letter_index]:
                            print('\n')
                            picking_item = False
                        else:
                            p_item_usage(p_inventory[letters.index(choice)])
                            picking_item = False
                    else:
                        print('That is not an option\n')
                        w()
                
            else:
                print('You have no items.')
        print()
        w()
        
#CODING THE GAME LETS GOO IM ALMOST FINISHED!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
game = True



print('''
██╗    ██╗███████╗██╗      ██████╗ ██████╗ ███╗   ███╗███████╗
██║    ██║██╔════╝██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝
██║ █╗ ██║█████╗  ██║     ██║     ██║   ██║██╔████╔██║█████╗
██║███╗██║██╔══╝  ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝
╚███╔███╔╝███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗
 ╚══╝╚══╝ ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝
''')
w()
print('\n\n')
time.sleep(0.5)
print('\n\n')
time.sleep(0.5)
print('\n\n\n')
time.sleep(0.5)
guy = input('I will not explain the rules.\n\nInsert any input to continue.').lower()
print('\n'*67)


first_time = True

def get_items():
    item_count = (random.randint(0,999999) % 3) + 2
    print(f'\nYou each get {item_count} items.\n')
    w()
    print('Insert any input to collect your items.\n')
    
    for i in range((item_count)):
        if len(d_inventory) == 8:
            break
        else:
            d_inventory.append(item_list[((random.randint(0,99999)) % 9)])
        
    for i in range((item_count)):
        input()
        p_inventory.append(item_list[((random.randint(0,99999)) % 9)])
        print(f'{p_inventory[-1]}')
        if len(p_inventory) == 9:
            w()
            print("\nOh...\n")
            w()
            print('No more room. Tough Luck\n')
            p_inventory.pop(-1)
            break
    w()
    print('\n'*67)
shotgun = []
while game:
    
    while turn == 4:
        d_inventory = []
        p_inventory = []
        d_health = 0
        p_health = 0
        shotgun = []
        w()
        print('\n'*67)
        w()
        if d_health < p_health:
            print('''
██████╗ ██╗      █████╗ ██╗   ██╗███████╗██████╗
██╔══██╗██║     ██╔══██╗╚██╗ ██╔╝██╔════╝██╔══██╗
██████╔╝██║     ███████║ ╚████╔╝ █████╗  ██████╔╝
██╔═══╝ ██║     ██╔══██║  ╚██╔╝  ██╔══╝  ██╔══██╗
██║     ███████╗██║  ██║   ██║   ███████╗██║  ██║
╚═╝     ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝

██╗    ██╗██╗███╗   ██╗███████╗██╗
██║    ██║██║████╗  ██║██╔════╝██║
██║ █╗ ██║██║██╔██╗ ██║███████╗██║
██║███╗██║██║██║╚██╗██║╚════██║╚═╝
╚███╔███╔╝██║██║ ╚████║███████║██╗
 ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝
''')
        elif p_health < d_health:
            print('''
██████╗ ███████╗ █████╗ ██╗     ███████╗██████╗
██╔══██╗██╔════╝██╔══██╗██║     ██╔════╝██╔══██╗
██║  ██║█████╗  ███████║██║     █████╗  ██████╔╝
██║  ██║██╔══╝  ██╔══██║██║     ██╔══╝  ██╔══██╗
██████╔╝███████╗██║  ██║███████╗███████╗██║  ██║
╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝

██╗    ██╗██╗███╗   ██╗███████╗██╗
██║    ██║██║████╗  ██║██╔════╝██║
██║ █╗ ██║██║██╔██╗ ██║███████╗██║
██║███╗██║██║██║╚██╗██║╚════██║╚═╝
╚███╔███╔╝██║██║ ╚████║███████║██╗
 ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝''')
            w()
            print('''
██████╗ ██╗      █████╗ ██╗   ██╗  
██╔══██╗██║     ██╔══██╗╚██╗ ██╔╝                       
██████╔╝██║     ███████║ ╚████╔╝ 
██╔═══╝ ██║     ██╔══██║  ╚██╔╝  
██║     ███████╗██║  ██║   ██║   
╚═╝     ╚══════╝╚═╝  ╚═╝   ╚═╝  
                                        ██████╗
 █████╗  ██████╗  █████╗ ██╗███╗   ██╗ ██╔═══██╗                       
██╔══██╗██╔════╝ ██╔══██╗██║████╗  ██║ ╚═══╗██╔╝        
███████║██║  ███╗███████║██║██╔██╗ ██║     ██╔╝
██╔══██║██║   ██║██╔══██║██║██║╚██╗██║     ╚═╝
██║  ██║╚██████╔╝██║  ██║██║██║ ╚████║     ██╗
╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝     ╚═╝




██╗   ██╗        ██████╗   ██████╗        ███╗   ██╗
╚██╗ ██╔╝       ██╔═══██╗  ██╔══██╗       ████╗  ██║
 ╚████╔╝        ██║   ██║  ██████╔╝       ██╔██╗ ██║
  ╚██╔╝         ██║   ██║  ██╔══██╗       ██║╚██╗██║
   ██║          ╚██████╔╝  ██║  ██║       ██║ ╚████║
   ╚═╝           ╚═════╝   ╚═╝  ╚═╝       ╚═╝  ╚═══╝ 
''')
            game_answer = input().lower()
            if game_answer.startswith('y'):
                print('\nVery well then...\n')
                w()
                turn = 3
            if game_answer.startswith('n'):
                print('\nTally Ho!')
                w()
                quit()
                
    while turn == 3:
        saw_active = False
        p_cuff_active = False
        d_cuff_active = False
        l_amt = 0
        b_amt = 0
        d_knowledge()
        get_health()
        shotgun = load_shotgun()
        d_knowledge()
        w()
        if l_amt == 1:
            print(f'There is {l_amt} live shell')
        else:
            print(f'There are {l_amt} live shells')
        if b_amt == 1:
            print(f'and {b_amt} blank shell.\n')
        else:
            print(f'and {b_amt} blank shells.\n')
        w()
        print(f'You each are given {max_health} health.\n')
        w()
        get_items()
        print('\n'*67)
        turn = 1
        
    while turn == 1:
        if (p_health or d_health) <= 0:
            turn = 4
        player()
        if (p_health or d_health) <= 0:
            turn = 4
    while turn == 2:
        if (p_health or d_health) <= 0:
            turn = 4
        dealer()
        if (p_health or d_health) <= 0:
            turn = 4
        
    while turn == 0:
        saw_active = False
        p_cuff_active = False
        d_cuff_active = False
        l_amt = 0
        b_amt = 0
        d_knowledge()
        shotgun = load_shotgun()
        w()
        d_knowledge()
        print(f'The shotgun has {l_amt} lives and {b_amt} blanks')
        w()
        get_items()
        print('\n'*67)
        turn = 1
