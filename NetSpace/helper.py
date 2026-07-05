def log(string, gameLog):
    gameLog.append(string)
    if len(gameLog) > 10:
        gameLog.pop(0)