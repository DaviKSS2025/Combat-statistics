_players = []

def Read_file():
    with open('partida.txt', 'r', encoding='utf-8') as file:
    
        for line in file:
            data = line.strip().split(";")
    
            player = {
                'NomeDoJogador': data[0],
                'Classe': data[1],
                'Kills': int(data[2]),
                'Deaths': int(data[3]),
                'DanoCausado': int(data[4])
                }
            _players.append(player)

def Return_list():
    return _players;

def Calculate_KDA(player):
    if player['Deaths'] == 0:
        return player['Kills']
    else:
        return (player['Kills'] / player['Deaths'])

def ShowPlayersFromClass(_players, classID):
    return [player for player in _players if player['Classe'] == classID]

def ShowHighestDamage(_players):
    highestDamage = -1
    for player in _players:
        if player['DanoCausado'] > highestDamage:
            highestDamage = player
    return highestDamage

def AverageMatchKills(_players):
    totalKills = 0;
    for player in _players:
        totalKills += player['Kills']
    return round(totalKills / len(_players), 2)

def BestKDAPlayers(_players, _killcriterion):
    bestKillers = []
    for player in _players:
        if Calculate_KDA(player) > _killcriterion:
            bestKillers.append(player['NomeDoJogador'].upper())
    return bestKillers
