# Create a Node class to represent each customer in the waitlist
class Node:
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''
    def __init__(self, name):
        self.name = name
        self.next = None    
    



# Create a LinkedList class to manage the waitlist
class LinkedList:
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    def __init__(self):
        self.head = None

    def add_front(self, name):
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node

    def add_end(self, name):
        new_node = Node(name)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

        return f"{name} added to the end of the waitlist"

    def remove(self, name):
        previous = None
        current = self.head

        while current is not None:
            if current.name == name:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return f"Removed {name} from the waitlist"

            previous = current
            current = current.next

        return f"{name} not found"

    def print_list(self):
        if self.head is None:
            print("The waitlist is empty")
            return

        print("Current waitlist:")
        current = self.head
        while current is not None:
            print(f"- {current.name}")
            current = current.next    


def waitlist_generator():
    # Create a new linked list instance
    waitlist = LinkedList()
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            # Call the add_front method
            waitlist.add_front(name)

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            # Call the add_end method
            print(waitlist.add_end(name))

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            # Call the remove method
            print(waitlist.remove(name))
            
        elif choice == "4":
            waitlist.print_list()
                    
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")
if __name__ == "__main__":
    waitlist_generator()
# Call the waitlist_generator function to start the program


'''
# Design Memo
#
# I used a singly linked list to keep customers in the order they should
# be served. Each node stores one customer's name and a reference called
# next. When a VIP joins, the new node points to the customer who was
# previously first. When a general customer joins, the program follows
# the links until it finds the last customer and adds the new node there.
# Printing the waitlist follows those same links, so the names appear in
# the order the support staff should see them.
#
# The head tells the program where the line starts. It is None when the
# waitlist is empty. If Jordan, Morgan, and Taylor are waiting in that
# order, removing Morgan means changing Jordan's next reference to Taylor.
# The head still points to Jordan. If Jordan leaves instead, the head
# moves to Morgan. This distinction matters because the first customer
# has no previous node whose link can be updated.
#
# An engineer might choose this structure for an event support tool where
# staff frequently add priority customers to the front. That operation
# takes the same number of steps whether five people or five hundred are
# waiting. Searching for a name takes longer as the line grows because
# the program may need to check every node. If adding general customers
# became the most frequent operation, keeping a reference to the last
# node would let staff append customers without traversing the entire list.
'''
