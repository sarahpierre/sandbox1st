from pathlib import Path

name = input("What's your name? ")
city = input("What city do you live in? ")

states_path = Path(__file__).parent / 'us_states.txt'
try:
    with states_path.open(encoding='utf-8') as f:
        states = {line.strip().lower() for line in f if line.strip()}
except FileNotFoundError:
    states = set()

while True:
    state = input("What state do you live in? ")
    if state.strip().lower() in states:
        break
    print("Error: state not recognized. Please try again.")

print(f"welcome {name} from {city}")
