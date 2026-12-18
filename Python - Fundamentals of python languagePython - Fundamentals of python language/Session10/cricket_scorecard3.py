team_players=("Shubhman Gill","Rohit Sharma","Virat Kohli","Ishan Kishan","Shreyas Iyyer","Ravindra jadeja","Nitishkumar Reddy","Jasprit Bumrah","Kuldeep Yadav","Axar Patel","Mohammad Siraj")

team_runs=(50,120,100,44,84,10,21,2,9,4,6)

openers=team_players[:2]

print("The Openers : ",openers)

middle=team_players[3:8]

print("The middle order : ",middle)

print("Last 3 players : ",team_players[-3:])

print("Captain First name : ",team_players[0].split()[0])

print("Captain Last name : ",team_players[0].split()[-1])

highest=team_runs[0]

for run in team_runs:
    if run > highest:

        highest=run

position=team_runs.index(highest)

print("Highest Score : ",highest)
print("Top Scorer : ",team_players[position])

reserved=("Arshdeep Singh","Gurnoor Brar","K L Rahul")

full_squad=team_players+reserved

print("Full Squad : ",full_squad)
print("Total Players : ",len(full_squad))

print("Player Names : ")

for names in full_squad:
    print(names)