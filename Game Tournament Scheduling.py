players = ["TeamA", "TeamB", "TeamC", "TeamD"]
burst_time = [5, 3, 7, 4]  
quantum = 2
remaining = burst_time.copy()
time = 0

print("Game Tournament Scheduling (Round Robin):\n")

while True:
    done = True
    for i in range(len(players)):
        if remaining[i] > 0:
            done = False
            if remaining[i] > quantum:
                time += quantum
                remaining[i] -= quantum
                print(f"{players[i]} played for {quantum} mins -> Remaining: {remaining[i]}")
            else:
                time += remaining[i]
                print(f"{players[i]} finished at {time} mins")
                remaining[i] = 0
    if done:
        break
