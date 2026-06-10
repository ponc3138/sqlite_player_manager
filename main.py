import sqlite3
conn = sqlite3.connect('players.db')
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS players(
            name TEXT, 
            age INTEGER, 
            nationality TEXT, 
            team TEXT, 
            position TEXT)""");


fields = ('name', 'age', 'nationality', 'team', 'position')

def add_player_data(data):

    cur.execute("""INSERT INTO players VALUES
                (?, ?, ?, ?, ?)
                """, data)
    conn.commit()

def search_player(name):

    result = cur.execute("""SELECT * 
                FROM players 
                WHERE name LIKE ?
                """, ('%' + name + '%', ))
    return result.fetchall()
    
def get_player_data():
    name = input("Name: ")
    while True: 
        try: 
            age = int(input("Age: "))
            break
        except ValueError:
            print("Invalid age. Please enter a number")

    nationality = input("Nationality: ")
    team = input("Team: ")
    position = input("Position: ")
    data = [name, age, nationality, team, position]

    return data

def view_players():
    rows = cur.execute("""SELECT * 
                       FROM players""").fetchall()
    
    return rows


def update_player(name, field, change):
    # Decided to use f string to inject 'field' to SQL query because SQLite doesn't 
    # support column placeholders. 'Field' is checked to make sure it's valid before 
    # it's passed into the function 
    cur.execute(f"""UPDATE players
                SET {field} = ?
                WHERE LOWER(name) = ? 
                """,(change, name))
    conn.commit()

def get_single_player(name):
    row = cur.execute("""SELECT * 
                      FROM players 
                      WHERE LOWER(name) = ?
                      """, (name,))
    return row.fetchone()

def get_team_players(team_name):
    result = cur.execute(""" SELECT * 
                FROM players
                WHERE LOWER(team) = ?
                """,(team_name, )).fetchall()
    return result

def delete_player_data(name):
    cur.execute("""DELETE 
                FROM players
                WHERE LOWER(name) = ? 
                """,(name,))
    conn.commit()

def delete_data():
    cur.execute("""DELETE
                FROM players""")
    conn.commit()



def main():

    while True:
        try: 
            choice = int(input("""
        1. Add Player
        2. View Players
        3. Search Player
        4. Update Player Data
        5. Delete Player
        6. Delete ALL data
        7. Get players in a Team
        8. Quit\n"""))
        except ValueError:
            print("Please enter a number\n")
            continue

        if(choice == 1):
            data = get_player_data()
            add_player_data(data)

        elif(choice == 2):
            players = view_players()
            if(not players):
                print("No players found")
            else:
                for player in players:
                    print(player)

        elif(choice == 3):
            name = input("Player name: ")
            result = search_player(name)
            if(not result):
                answer = input("""Player not found. Would you like to add player?
                            \nY or N: """).lower()
                if(answer == 'y'):
                    data = get_player_data()
                    add_player_data(data)
                else: 
                    continue
            else:
                print(result)

        elif(choice == 4):
            name = input("Player name to update: ").lower()
            player = get_single_player(name)
            if(not player):
                print("Player not found!")
                continue
            else: 
                print(player)
                field = input("What field would you like to update: ").lower()
                if(field not in fields):
                    print("Invalid field")
                    continue
                change = input(f"Input new {field}: ")
                if(field == 'age'):
                    try:
                        change = int(change)
                    except ValueError: 
                        print("Invalid age")
                        continue
                update_player(name, field, change)
                if(field == 'name'):
                    print(get_single_player(change.lower()))
                else: 
                    print(get_single_player(name))

        
        elif(choice == 5):
            name = input("Enter player name: ").lower()
            row = get_single_player(name)
            if(not row):
                print("Player not found")
            else: 
                answer = input(f"Are you sure you want to delete this data: \n{row}\n").lower()
                if(answer == 'y' or answer == 'yes'):
                    delete_player_data(name)
                    print("Player deleted\n")

        elif(choice == 6):
            answer = input("Are you sure you want to delete all data?\n").lower()
            if(answer == 'y' or answer == 'yes'):
                delete_data()
                print("Data deleted!")
            else:
                continue
        elif(choice == 7):
            team = input("Team Name: ").lower()
            players = get_team_players(team)
            if(not players):
                print("No players found on that team")
            else: 
                for player in players:
                    print(player)

        elif(choice == 8):
            print("Goodbye!")
            break
        
        else: 
            print("Invalid Choice")

if __name__ == "__main__":
    main()