import csv
import random

class Person:
    def __init__(self, name: str, email: str):
        self.name = name.strip()
        self.email = email.strip()
    
    def __repr__(self):
        return f"Person(name='{self.name}', email='{self.email}')"

def read_participants(filepath: str) -> list[Person]:
    '''Read participants from a csv file'''
    participants = []
    with open(filepath,"r") as f:
        reader = csv.reader(f)
        for raw in reader:
            if len(raw) >= 2:
                participants.append(Person(raw[0], raw[1]))
    return participants

def generate_matches(participants: list[Person]) -> list[tuple[Person,Person]]:
    '''generate secret Santa matches ensuring no self-matches'''
    if len(participants) < 2:
        raise ValueError()
    
    #shuffle and create a cycle: 
    shuffled = participants.copy()
    random.shuffle(shuffled)

    matches = []
    for i in range(len(shuffled)):
        giver = shuffled[i]
        receiver = shuffled[(i+1)%len(shuffled)]
        matches.append((giver,receiver))

    return matches

def print_matches(matches: list[tuple[Person, Person]]) -> None:
    """Print Secret Santa matches."""
    print("\n🎄 Secret Santa Matches 🎄")
    print("-" * 40)
    for giver, receiver in matches:
        print(f"{giver.name} ({giver.email}) → {receiver.name}")
    print("-" * 40)


def main():
    file_path = 'participants.csv'

    paritipants = read_participants(file_path)
    print(f"Loaded {len(paritipants)} participants")

    matches = generate_matches(paritipants)
    print_matches(matches)

if __name__ == "__main__":
    main()

    


