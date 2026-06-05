# Retro-Cinema Seat Booking CLI

A standalone Python-based command-line movie reservation tool that renders ASCII seating maps and processes mock ticket checkouts.

## How to Run
```bash
python cinema.py
```

## Features
- **Interactive Theater Layout**: Displays a 5x6 visual seating map with occupied vs. free seats.
- **Seat validation routines**: Guards against index bounds and already occupied seats.
- **ANSI Terminal Colors**: Highlights active status sheets, available seats, and warnings.
- **Persistent memory session**: Keep booking seats within the running terminal runtime to see maps update dynamically.
