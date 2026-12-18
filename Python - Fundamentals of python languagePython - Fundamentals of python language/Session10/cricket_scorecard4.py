team_players=("Shubhman Gill","Rohit Sharma","Virat Kohli","Ishan Kishan","Shreyas Iyyer","Ravindra jadeja","Nitishkumar Reddy","Jasprit Bumrah","Kuldeep Yadav","Axar Patel","Mohammad Siraj")

reserved=("Arshdeep Singh","Gurnoor Brar","K L Rahul")

team_runs=(50,120,100,44,84,10,21,2,9,4,6)

team_players_list=list(team_players)

team_players_list[7]=reserved[0]

team_players=tuple(team_players_list)

print("Final Scorecard : ")

total_runs=0

for i in range(len(team_players)):

    print(team_players[i],"-",team_runs[i])

    total_runs=total_runs+team_runs[i]

print("Total team runs : ",total_runs)