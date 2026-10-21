import itertools

def readfile(filename:str):
    with open(filename, 'r') as f:
        round_count = int(f.readline())
        round_poins = [int(x) for x in f.readline().split(" ")]
        goal_points = int(f.readline())

    return round_count, round_poins, goal_points

def testfor_any_existing_seqence(round_points, goal_points):
    point_sum = 0
    for points in round_points:
        # if there are rounds over after they got the goal
        if point_sum >= goal_points:
            return False
        point_sum += points
    return True

def search_through_all_rounds(round_points, goal_points):
    global_insignificant_rounds = []

    def _helper(sequence:str, gathered_points:int, played_rounds:int=0):
        # enough points were gathered -> win
        if gathered_points >= goal_points:
            return {sequence}
        # points to earn is smaller than points that are needed to win -> loss
        if sum(round_points[played_rounds:]) < goal_points - gathered_points:
            return set()
        
        win_sequences_roundloss = _helper(sequence + '0', gathered_points, played_rounds+1)

        win_sequences_roundwin = _helper(sequence + '1', gathered_points + round_points[played_rounds], played_rounds+1)

        cut_sequences_loss = {seq[played_rounds+1:] for seq in win_sequences_roundloss}
        cut_sequences_win = {seq[played_rounds+1:] for seq in win_sequences_roundwin}

        print(".   "*(played_rounds+1), cut_sequences_loss, cut_sequences_win)
        if cut_sequences_loss == cut_sequences_win:
            global_insignificant_rounds.append((played_rounds+1, sequence))

        return win_sequences_roundwin.union(win_sequences_roundloss)
        
    winning_sequences = _helper("", 0)
    print()
    print(winning_sequences)
    print(global_insignificant_rounds)



if __name__ == "__main__":
    round_count, round_points, goal_points = readfile("testfiles/punkte01.txt")
    print(round_count, round_points, goal_points) 

    erg = search_through_all_rounds(round_points, goal_points)
    print(erg)