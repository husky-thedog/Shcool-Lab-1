#!/usr/bin/env python3
# GitHub Lab 3: Recursive Tower of Hanoi

def tower_of_hanoi(n, source_peg, target_peg, auxiliary_peg):
    count_moves = 0
    # TO DO: Add Recursion for Game
    
    # we use if condition to check if n is equal to 1 
    if n == 1:
        print(f"Move disk 1 from peg {source_peg} to peg {target_peg}")
        return 1
    # if n is greater than 1 then we use recursion to move the disks
    else:
        # move n-1 disks from source to auxiliary peg
        count_moves += tower_of_hanoi(n - 1, source_peg, auxiliary_peg, target_peg)
        # move the nth disk from source to target peg
        print(f"Move disk {n} from peg {source_peg} to peg {target_peg}")
        
        # increment the count_moves by 1
        count_moves += 1
        # move the n-1 disks from auxiliary to target peg 

        count_moves += tower_of_hanoi(n - 1, auxiliary_peg, target_peg, source_peg)
    return count_moves

# TO DO: Finish the main() function
def main():
    # Get User Input
    # try and except block to handle invalid input
    try:
        num_disks = int(input("# of Disks: "))
        # Call Recursive Function
        total_moves = tower_of_hanoi(num_disks, 'A', 'C', 'B')
        print(f"Total moves: {total_moves}")
    except ValueError:
        print("Please enter a valid number of disks to start the game.")
        return


# DO NOT MODIFY BELOW
if __name__ == "__main__":
    # Call Main Program
    main()
