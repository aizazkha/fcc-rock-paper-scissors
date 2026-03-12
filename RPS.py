def player(prev_play, opponent_history=[], play_order={}):
    # 1. Reset history for a new match
    if not prev_play:
        opponent_history.clear()
    else:
        opponent_history.append(prev_play)

    prediction = 'P' # Default fallback
    
    # 2. Use n=5 to catch the more complex logic used by Abbey and Mrugesh
    n = 5

    if len(opponent_history) > n:
        # Build the pattern dictionary
        pattern = "".join(opponent_history[-n:])
        play_order[pattern] = play_order.get(pattern, 0) + 1
        
        # Predict the next move based on the last 4 moves
        last_few = "".join(opponent_history[-(n-1):])
        potential_next = [last_few + "R", last_few + "P", last_few + "S"]
        
        sub_order = {
            k: play_order[k]
            for k in potential_next if k in play_order
        }

        if sub_order:
            prediction = max(sub_order, key=sub_order.get)[-1]

    # 3. Counter the predicted move
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    return ideal_response[prediction]