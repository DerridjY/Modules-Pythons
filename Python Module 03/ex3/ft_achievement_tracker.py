print("=== Achievement Tracker System ===\n")
alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
charlie = {'level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon',
           'perfectionist'}
print(f"Player alice achievements: {alice}")
print(f"Player bob achievements: {bob}")
print(f"Player charlie achievements: {charlie}")
print("\n=== Achievement Analytics ===")
all_uniqu = alice | bob | charlie
print(f"All unique achivements: {all_uniqu}")
print(f"Total unique achievements: {len(all_uniqu)}\n")
inter = alice & bob & charlie
print(f"Common to all players: {inter}")
diffa = alice - (charlie | bob)
diffb = bob - (charlie | alice)
diffc = charlie - (alice | bob)
diff = diffa | diffb | diffc
print(f"Rare achievements (1 player): {diff}\n")
albcom = alice & bob
print(f"Alice vs Bob common: {albcom}")
aliceun = alice - bob
print(f"Alice unique: {aliceun}")
bobun = bob - alice
print(f"Bob unique: {bobun}")
