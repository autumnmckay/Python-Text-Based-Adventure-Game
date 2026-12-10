

# Display an introduction screen in a saved value for later use
def introduction():
    # Print a main menu and the game instructions
    print()
    print("Virus Defeater Chapter 1 ")
    print()
    print(
        'You just got hired at your dream job today is your first day opening. However...')
    print('There is a virus on the loose taking over the building defeat the virus before you boss arrives or you will lose your job')
    print(' ')
    print('Navigate the building and collect all the items to defeat the Virus')
    print('If you do not collect all the items before encountering the Virus you will lose the game')
    print('')
    print("To navigate type a valid direction [North, South, East, or West]")
    print("To collect items type 'grab' item when you encounter them")
    print(' ')
    print('If you wish to end the game early you can always type exit at any time')


# Function to show the player's current status (room and inventory)
def updates(current_room, inventory, rooms):
    # Print the current room the player is in
    print(f"You are currently in the {current_room}")

    # Print the current inventory of items collected by the player
    print(f"Your current inventory contains: {inventory}")


    if 'item' in rooms[current_room] and rooms[current_room]['item'] not in inventory:
        print(f"You found an item in the room : {rooms[current_room]['item']}")

    print()


# Function to determine the new room based on the player's move
def get_new_room(current_room, direction, rooms):
    # Check if the direction is valid in the current room's dictionary
    if direction in rooms.get(current_room, {}):
        # Return the new room based on the direction
        return rooms[current_room][direction]
    # Return None if the direction is not valid
    return None


# Main function that runs the game
def main():
    # Dictionary containing all the values of rooms items and moves
    rooms = {
        'Entrance': {'East': 'Storage Room', 'South': 'Display Room'},
        'Storage Room': {'West': 'Entrance', 'item': 'Shield'},
        'Display Room': {'North': 'Entrance', 'South': 'Office', 'East': 'Bathroom', 'West': 'Hugos Office',
                         'item': 'Armor'},
        'Office': {'North': 'Display Room', 'East': 'Hardware Room', 'item': 'Book'},
        'Hardware Room': {'West': 'Office', 'item': 'Fuse'},
        'Bathroom': {'North': 'Break Room', 'West': 'Display Room', 'item': 'Sword'},
        'Break Room': {'South': 'Bathroom', 'Monster': 'Virus'},
        'Hugos Office': {'East': 'Display Room', 'item': 'Remote'}}

    # Start the player in a room of your choice to begin navigation
    current_room = 'Entrance'
    #Create an empty list to add and store values later
    inventory = []

#show the initial introduction
    introduction()

    # Call the function to show the player's initial status
    updates(current_room, inventory, rooms)



    # Create a While loop to start an infinite loop that will start the game
    while current_room != 'exit':
        if 'item' in rooms[current_room] and rooms[current_room]['item'] not in inventory:
            item = rooms[current_room]['item']

            # Give the user interactive abilities with the move or grab options
            action = input(f"There is a {item} here. Type 'grab' to add this item to your inventory").strip().lower()

            if action == 'grab':
                inventory.append(item)      #append function will add items to the inventory
                print(f"{item} has been collected.")
                print('Updated Inventory:', inventory)

            elif action != 'move':
                print("Type grab or move to continue the game or type exit if you would like to end the game")
                continue

        move = input("Enter the next direction you would like to travel in [North, South, East or West]:  ").strip().capitalize()
        # exit function with a break statement ends the loop instantly
        if move.lower() == 'exit':
            print("You have ended the game :(")
            break

        # Get the new room based on the player's move
        location = get_new_room(current_room, move, rooms)
        if location:
            # Update the current room if the move is valid
            current_room = location
            # Show the updated status after the move
            updates(current_room, inventory, rooms)
        else:
            print("Whoops you cant go that way choose another direction")

        # Check for the win condition: if all 6 items are collected and the player is in the 'Secret Hideout'
        if len(inventory) == 6 and current_room == 'Break Room':
            print("You collected all the items and defeated the Virus before Hugo arrived! You won the game")
            break

        # Check for the lose condition: if the player reaches the 'Secret Hideout' without collecting all 6 items
        if current_room == 'Break Room' and len(inventory) < 6:
            print('You encountered the Virus but you didnt have the necessary equipment to defeat it...You lost to the Virus')
            break


if __name__ == "__main__":
    # Start the game
    main()
