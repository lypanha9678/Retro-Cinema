#!/usr/bin/env python3
import sys

# ANSI Colors
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
CYAN = "\033[36m"

# Movie Catalog
MOVIES = {
    "1": {"title": "Interstellar: Special Edition", "price": 8.50, "time": "2:30 PM"},
    "2": {"title": "Inception (Restored 4K)", "price": 7.00, "time": "6:00 PM"},
    "3": {"title": "The Matrix (Classic Retro)", "price": 6.50, "time": "9:30 PM"}
}

# Seating charts representation: 5 rows (A-E), 6 columns (1-6)
# False represents Empty/Available, True represents Booked/Reserved
seating_charts = {
    "1": [[False]*6 for _ in range(5)],
    "2": [[False]*6 for _ in range(5)],
    "3": [[False]*6 for _ in range(5)]
}

# Mock some pre-booked seats for realism
seating_charts["1"][0][2] = True
seating_charts["1"][2][4] = True
seating_charts["2"][1][1] = True
seating_charts["2"][3][5] = True
seating_charts["3"][4][0] = True
seating_charts["3"][0][5] = True

def draw_seating_chart(movie_id):
    chart = seating_charts[movie_id]
    print(f"\n{BOLD}        === SCREEN ==={RESET}")
    print("   1    2    3    4    5    6")
    print(" -----------------------------")
    for r_idx, row in enumerate(chart):
        row_char = chr(65 + r_idx)  # A, B, C, D, E
        seat_strings = []
        for occupied in row:
            if occupied:
                seat_strings.append(f"{RED}[X]{RESET}")
            else:
                seat_strings.append(f"{GREEN}[ ]{RESET}")
        print(f"{row_char} " + "  ".join(seat_strings))
    print(" -----------------------------")
    print(f"Legend: {GREEN}[ ] Available{RESET}  {RED}[X] Booked{RESET}\n")

def book_seat(movie_id):
    movie = MOVIES[movie_id]
    chart = seating_charts[movie_id]
    
    while True:
        draw_seating_chart(movie_id)
        seat_input = input("Enter seat code to reserve (e.g. B3) or 'Q' to go back: ").strip().upper()
        
        if seat_input == 'Q':
            return
            
        if len(seat_input) != 2:
            print(f"{RED}Invalid format! Use Row letter + Column number (e.g. A4).{RESET}")
            continue
            
        row_char, col_char = seat_input[0], seat_input[1]
        row_idx = ord(row_char) - 65
        
        try:
            col_idx = int(col_char) - 1
        except ValueError:
            print(f"{RED}Invalid column number!{RESET}")
            continue
            
        if not (0 <= row_idx < 5) or not (0 <= col_idx < 6):
            print(f"{RED}Seat code out of bounds! Rows are A-E, Columns are 1-6.{RESET}")
            continue
            
        if chart[row_idx][col_idx]:
            print(f"{RED}Seat {seat_input} is already occupied! Select another seat.{RESET}")
            continue
            
        # Complete mock booking
        chart[row_idx][col_idx] = True
        print(f"\n{BOLD}{GREEN}✔ Reservation successful for Seat {seat_input}!{RESET}")
        print(f"Ticket Price: {YELLOW}${movie['price']:.2f}{RESET}")
        print("Enjoy your show!")
        return

def main():
    while True:
        print(f"\n{BOLD}{CYAN}==================================================")
        print(f"            RETRO-CINEMA BOOKING SYSTEM           ")
        print(f"=================================================={RESET}")
        print("Select a Movie:")
        for key, val in MOVIES.items():
            print(f"{key}) {BOLD}{val['title']}{RESET} [{val['time']}] - ${val['price']:.2f}")
        print("Q) Exit Booking Panel")
        
        choice = input("\nChoice: ").strip()
        
        if choice.upper() == 'Q':
            print("\nThank you for visiting Retro-Cinema! Goodbye.\n")
            sys.exit(0)
            
        if choice in MOVIES:
            book_seat(choice)
        else:
            print(f"{RED}Invalid choice! Select a movie number (1-3) or Q.{RESET}")

if __name__ == "__main__":
    main()
