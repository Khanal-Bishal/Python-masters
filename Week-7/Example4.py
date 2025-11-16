'''
1️⃣ Get a sublist of the first 3 movies.
→ first_three

2️⃣ Get the last 2 movies.
→ last_two

3️⃣ Get all movies from index 2 to index 6 (inclusive of 2, exclusive of 7).
→ mid_section

4️⃣ Reverse the playlist.
→ reversed_playlist

5️⃣ Every second movie (odd indices only).
→ every_second

6️⃣ Replace the middle three movies (indices 4–6) with new titles:
["Oppenheimer", "Dune", "Barbie"]

7️⃣ Insert two “Classic” movies at the beginning (use slicing, not insert or append):
["The Godfather", "Pulp Fiction"]

8️⃣ Delete the last three movies using slicing.

9️⃣ Make a copy of the current playlist using slicing.
→ playlist_copy (should be independent — modifying one shouldn’t affect the other)
'''

playlist = [
    "Inception", "Avatar", "Titanic", "Interstellar", "The Matrix",
    "Gladiator", "Parasite", "Joker", "Frozen", "Avengers"
]

first_three = playlist[:3]
last_two = playlist[-2:]
mid_section = playlist[2:7]
reversed_playlist = playlist[::-1]
every_second = playlist[1::2]
playlist[4:6] = ["Oppenheimer", "Dune", "Barbie"]
playlist = playlist[:len(playlist)-3]
playlist_copy = playlist[0:len(playlist)]
