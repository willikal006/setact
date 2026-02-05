# ============================================
# 🎵 Music Playlist Analyzer - Student Activity
# ============================================

# ============================================
# SAMPLE DATA - Don't modify this section
# ============================================
# Pre-loaded playlists for demonstration
SAMPLE_PLAYLISTS = {
    "Alice": {"Bohemian Rhapsody", "Hotel California", "Stairway to Heaven",
              "Sweet Child O Mine", "Smells Like Teen Spirit", "Back in Black"},
    "Bob": {"Hotel California", "Imagine", "Smells Like Teen Spirit",
            "Wonderwall", "Back in Black", "Hey Jude"},
    "Carol": {"Stairway to Heaven", "Sweet Child O Mine", "November Rain",
              "Nothing Else Matters", "Bohemian Rhapsody", "Comfortably Numb"},
    "Dave": {"Imagine", "Hey Jude", "Let It Be", "Yesterday",
             "Come Together", "Here Comes the Sun"}
}

ALL_SONGS = {
    "Bohemian Rhapsody", "Hotel California", "Stairway to Heaven",
    "Sweet Child O Mine", "Smells Like Teen Spirit", "Back in Black",
    "Imagine", "Wonderwall", "Hey Jude", "November Rain",
    "Nothing Else Matters", "Comfortably Numb", "Let It Be",
    "Yesterday", "Come Together", "Here Comes the Sun",
    "Purple Rain", "Billie Jean", "Like a Rolling Stone",
    "What's Going On", "Respect", "Good Vibrations"
}

# ============================================
# GLOBAL VARIABLES - User's data
# ============================================
my_playlist = set()  # User's main playlist
recently_played = set()  # Songs played this session
favorites = set()  # User's favorite songs
friends_playlists = dict(SAMPLE_PLAYLISTS)  # Copy of sample data


# ============================================
# HELPER FUNCTION - Display formatting
# ============================================
def display_songs(songs, title="Songs"):
    """Pretty print a collection of songs."""
    print(f"\n🎵 {title} ({len(songs)} songs):")
    if not songs:
        print("   (empty)")
    else:
        for i, song in enumerate(sorted(songs), 1):
            print(f"   {i}. {song}")


def display_menu():
    """Show the main menu."""
    print("\n" + "=" * 50)
    print("🎵 PLAYLIST ANALYZER - Main Menu")
    print("=" * 50)
    print("1. View my playlist")
    print("2. Add songs to my playlist")
    print("3. Remove songs from my playlist")
    print("4. View a friend's playlist")
    print("5. Find songs in common with a friend")
    print("6. Find songs unique to me vs a friend")
    print("7. Get song recommendations")
    print("8. Combine playlists with a friend")
    print("9. Mark songs as favorites")
    print("10. View listening stats")
    print("11. Check playlist relationships")

    print("0. Exit")
    print("-" * 50)


# ============================================
# TODO #1: View My Playlist
# ============================================
def view_my_playlist():
    """Display the user's current playlist."""
    # TODO: Call display_songs() with my_playlist and an appropriate title
    # SOLUTION ADDED HERE:
    display_songs(my_playlist, "My Playlist")

    # TODO: Also display the number of songs using len()
    # SOLUTION ADDED HERE:
    print(f"Total: {len(my_playlist)} songs")


# ============================================
# TODO #2: Add Songs to Playlist
# ============================================
def add_songs():
    """Add songs to the user's playlist."""
    print("\n📀 Add Songs to Your Playlist")
    print("-" * 30)

    # Show available songs
    available = ALL_SONGS - my_playlist  # Songs not in playlist yet

    if not available:
        print("You already have all available songs!")
        return

    display_songs(available, "Available Songs")

    print("\nEnter song names (one per line, empty line to finish):")

    while True:
        song = input("  Song: ").strip()
        if not song:
            break

        # TODO: Check if the song is in ALL_SONGS (valid song)
        # SOLUTION ADDED HERE:
        if song in ALL_SONGS:
            my_playlist.add(song)
            print(f"   ✅ Added '{song}'")
        else:
            print("   ❌ Invalid song. Please choose from the list above.")

    print(f"\nYour playlist now has {len(my_playlist)} songs.")


# ============================================
# TODO #3: Remove Songs from Playlist
# ============================================
def remove_songs():
    """Remove songs from the user's playlist."""
    print("\n🗑️ Remove Songs from Your Playlist")
    print("-" * 30)

    if not my_playlist:
        print("Your playlist is empty!")
        return

    display_songs(my_playlist, "Your Current Playlist")

    print("\nEnter songs to remove (one per line, empty line to finish):")

    while True:
        song = input("  Remove: ").strip()
        if not song:
            break

        # TODO: Check if the song is in my_playlist
        # SOLUTION ADDED HERE:
        if song in my_playlist:
            my_playlist.discard(song)
            print(f"   🗑️ Removed '{song}'")
        else:
            print("   ❌ Song not found in your playlist.")

    print(f"\nYour playlist now has {len(my_playlist)} songs.")


# ============================================
# TODO #4: Find Common Songs (INTERSECTION)
# ============================================
def find_common_songs():
    """Find songs in common with a friend."""
    print("\n🤝 Find Songs in Common")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    # Show available friends
    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    # TODO: Find the INTERSECTION of my_playlist and friend_songs
    # SOLUTION ADDED HERE:
    common = my_playlist & friend_songs

    # Display results
    if common:
        display_songs(common, f"Songs You Share with {friend}")
        # TODO: Calculate what percentage of your songs are shared
        # SOLUTION ADDED HERE:
        if len(my_playlist) > 0:
            percentage = (len(common) / len(my_playlist)) * 100
            print(f"\n   You share {percentage:.1f}% of your library with {friend}!")
    else:
        print(f"\n😢 You and {friend} have no songs in common!")
        print("   Maybe check out their playlist for new music?")


# ============================================
# TODO #5: Find Unique Songs (DIFFERENCE)
# ============================================
def find_unique_songs():
    """Find songs unique to you vs a friend."""
    print("\n🎯 Find Unique Songs")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    print("Available friends:", ", ".join(friends_playlists.keys()))
    friend = input("Enter friend's name: ").strip()

    if friend not in friends_playlists:
        print(f"❌ {friend} not found!")
        return

    friend_songs = friends_playlists[friend]

    # TODO: Find songs in YOUR playlist but NOT in friend's playlist
    # SOLUTION ADDED HERE:
    only_mine = my_playlist - friend_songs

    # TODO: Find songs in FRIEND's playlist but NOT in yours
    # SOLUTION ADDED HERE:
    only_theirs = friend_songs - my_playlist

    # Display results
    display_songs(only_mine, f"Songs Only You Have")
    display_songs(only_theirs, f"Songs Only {friend} Has")


# ============================================
# TODO #6: Get Recommendations (DIFFERENCE)
# ============================================
def get_recommendations():
    """Suggest songs from friends' playlists."""
    print("\n💡 Song Recommendations")
    print("-" * 30)

    # TODO: Create a set of ALL songs from ALL friends' playlists
    # SOLUTION ADDED HERE:
    all_friend_songs = set()
    for songs in friends_playlists.values():
        all_friend_songs.update(songs)

    # TODO: Find songs your friends have that YOU don't have
    # SOLUTION ADDED HERE:
    recommendations = all_friend_songs - my_playlist

    if recommendations:
        display_songs(recommendations, "Recommended for You")
        print("\n   These songs are popular with your friends!")
    else:
        print("\n🎉 You already have all the songs your friends have!")


# ============================================
# TODO #7: Combine Playlists (UNION)
# ============================================
def combine_playlists():
    """Combine your playlist with a friend's."""
    print("\n🔀 Combine Playlists")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return


def mark_favorites():
    """Mark songs as favorites."""
    global favorites

    print("\n⭐ Mark Favorites")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    display_songs(my_playlist, "Your Playlist")
    display_songs(favorites, "Current Favorites")

    print("\nEnter songs to add to favorites (empty line to finish):")

    while True:
        song = input("  Favorite: ").strip()
        if not song:
            break

        # TODO: Check if the song is in my_playlist
        # YOUR CODE HERE:
        if song in my_playlist:
            favorites.add(song)
            print(f"   ✅ Added '{song}' to favorites!")
        else:
            print(f"   ❌ '{song}' is not in your playlist. Add it there first!")



    def mark_favorites():
        """Mark songs as favorites."""



    print("\n⭐ Mark Favorites")
    print("-" * 30)

    if not my_playlist:
        print("Add some songs to your playlist first!")
        return

    display_songs(my_playlist, "Your Playlist")
    display_songs(favorites, "Current Favorites")

    print("\nEnter songs to add to favorites (empty line to finish):")

    while True:
        song = input("  Favorite: ").strip()
        if not song:
            break

        # TODO: Check if the song is in my_playlist
        # YOUR CODE HERE:
        if song in my_playlist:
            favorites.add(song)
            print(f"   ✅ Added '{song}' to favorites!")
        else:
            print(f"   ❌ '{song}' is not in your playlist. Add it there first!")

    display_songs(favorites, "Your Favorites")

    def view_stats():
        """Display listening statistics."""
        print("\n📊 Your Listening Stats")
        print("-" * 30)

        # Basic stats
        print(f"📀 Total songs in playlist: {len(my_playlist)}")
        print(f"⭐ Favorite songs: {len(favorites)}")

        # TODO: Check if favorites is a subset of my_playlist
        # YOUR CODE HERE:
        is_valid = favorites.issubset(my_playlist)
        print(f"✅ Favorites valid (subset): {is_valid}")

        # TODO: Calculate percentage of playlist that are favorites
        # YOUR CODE HERE:
        if len(my_playlist) > 0:
            percent = (len(favorites) / len(my_playlist)) * 100
            print(f"📈 Favorites Percentage: {percent:.1f}%")
        else:
            print("📈 Favorites Percentage: 0% (Playlist empty)")

        # Compare with friends
        print(f"\n👥 Compared to Friends:")
        for friend, songs in friends_playlists.items():
            # TODO: Calculate how many songs you share with each friend
            # YOUR CODE HERE:
            common = my_playlist.intersection(songs)  # or my_playlist & songs
            print(f"   {friend}: {len(common)} songs in common")

            def check_relationships():
                """Check playlist subset/superset relationships."""
                print("\n🔍 Playlist Relationships")
                print("-" * 30)

                if not my_playlist:
                    print("Add some songs to your playlist first!")
                    return

                print("Available friends:", ", ".join(friends_playlists.keys()))
                friend = input("Enter friend's name: ").strip()

                if friend not in friends_playlists:
                    print(f"❌ {friend} not found!")
                    return

                friend_songs = friends_playlists[friend]

                print(f"\n📊 Comparing with {friend}:")
                print(f"   Your songs: {len(my_playlist)}")
                print(f"   {friend}'s songs: {len(friend_songs)}")

                # TODO: Check various relationships
                # YOUR CODE HERE:

                # 1. Is my_playlist a subset of friend_songs?
                if my_playlist.issubset(friend_songs):
                    print("   ✅ Your playlist is a SUBSET (They have all your songs)")
                else:
                    print("   ❌ Your playlist is NOT a subset")

                # 2. Is my_playlist a superset of friend_songs?
                if my_playlist.issuperset(friend_songs):
                    print("   ✅ Your playlist is a SUPERSET (You have all their songs)")
                else:
                    print("   ❌ Your playlist is NOT a superset")

                # 3. Are they disjoint (no common songs)?
                if my_playlist.isdisjoint(friend_songs):
                    print("   ⚪ Playlists are DISJOINT (No overlap)")
                else:
                    print("   ⚫ Playlists have overlap")

                # 4. Are they equal?
                if my_playlist == friend_songs:
                    print("   👯 Playlists are IDENTICAL")
                else:
                    print("   ≠  Playlists are DIFFERENT")
