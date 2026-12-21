# 沈野音樂歌單小工具
# 選歌排歌單，健身音樂

def add_song(playlist, title, artist):
    playlist.append(f"{title} - {artist}")
    return playlist

def show_playlist(playlist):
    for i, s in enumerate(playlist, 1):
        print(f"{i}. {s}")

if __name__ == "__main__":
    playlist = []
    add_song(playlist, "無中生有", "HOYO-MiX")
    add_song(playlist, "唯有追趕風的方向", "水鳥")
    show_playlist(playlist)
