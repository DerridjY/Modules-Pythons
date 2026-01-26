print("=== Game Analytics Dashboard ===\n")
player = {'alice': {'score': 2300, 'achiev count': 5,
                    'achievement': "level 10", 'last co': 1,
                    'kill count': 7},
          'bob': {'score': 1800, 'achiev count': 3,
                  'achievement': "level 10", 'last co': 2,
                  'kill count': 2},
          'charlie': {'score': 2150, 'achiev count': 7,
                      'achievement': "boss_slayer", 'last co': 3,
                      'kill count': 5},
          'diana': {'score': 2050, 'achiev count': 3,
                    'achievement': "first_kill", 'last co': 10,
                    'kill count': 4}}
print("=== List Comprehension Examples ===")
high_scorers = [name for name, val in player.items() if val["score"] > 2000]
doubled_scores = [data['score'] * 2 for data in player.values()]
active_player = [name for name, val in player.items() if val["last co"] < 5]
print(f"[High scorers (>2000): {high_scorers}]")
print(f"Scores doubled: {doubled_scores}")
print(f"Active players: {active_player}")
print("\n=== Dict Comprehension Examples ===")
player_scores = {name: val["score"] for name, val in player.items()
                 if val["last co"] < 5}
kill_ccount = {name: f"Kills: {val['kill count']}" for name,
               val in player.items() if val["last co"] < 5}
achiv_counts = {name: val["achiev count"] for name, val in player.items()
                if val["last co"] < 5}
print(f"Player scores: {player_scores}")
print(f"Kill count: {kill_ccount}")
print(f"Achievement counts: {achiv_counts}")
print("\n=== Set Comprehension Examples ===")
uniqu = {name for name in player}
unique_ach = {ach["achievement"] for ach in player.values()}
print(f"Unique players: {uniqu}")
print(f"Unique achievements: {unique_ach}")
