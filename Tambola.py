import random

def create_ticket():
    ticket = []
    while len(ticket) < 5:
        n = int(random.random() * 20) + 1
        if n not in ticket:
            ticket.append(n)
    return ticket

def draw_number(drawn):
    while True:
        num = int(random.random() * 20) + 1
        if num not in drawn:
            drawn.append(num)
            return num


players = int(input("Enter number of players: "))

tickets = []
marked = []

for i in range(players):
    ticket = create_ticket()
    tickets.append(ticket)
    marked.append([])
    print(f"Player {i+1} Ticket:", ticket)

drawn = []
found = False

for _ in range(20):

    input("\nPress Enter to draw number...")

    num = draw_number(drawn)
    print("Number Drawn:", num)

    for p in range(players):


      
        if num in tickets[p] and num not in marked[p]:
            marked[p].append(num)
            print(f"Player {p+1} Marked:", marked[p])

        if len(marked[p]) == 5:
            print(f"\n  HOUSE FULL! Player {p+1} Won ")
            found = True
            break

    if found:
        break

if not found:
    print("\nAttempts Exhausted! No Winner.")
