import os
import random
import unicodedata
import pygame

# Hàm bỏ dấu tiếng Việt để tìm kiếm dễ hơn
def no_accent_vietnamese(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

# Khởi tạo pygame mixer
pygame.mixer.init()

# Thư mục chứa nhạc
SONG_DIR = "songs"

# Lấy danh sách tất cả bài hát
songs = [f for f in os.listdir(SONG_DIR) if f.lower().endswith(('.mp3', '.wav'))]

if not songs:
    print("❌ Không tìm thấy bài hát nào trong thư mục 'songs/'. Hãy copy nhạc vào đó trước.")
    exit()

# Sắp xếp danh sách
songs.sort()

def play_song(path, repeat=False):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(-1 if repeat else 0)
    print(f"🎵 Đang phát: {os.path.basename(path)}")

def list_songs():
    print("\n🎶 DANH SÁCH BÀI HÁT:")
    for i, s in enumerate(songs, 1):
        print(f"{i}. {s}")
    print()

list_songs()

while True:
    cmd = input("👉 Nhập số / tên / 'shuffle' / 'repeat' / 'vol <0-1>' / 'exit': ").strip().lower()

    if cmd == "exit":
        pygame.mixer.music.stop()
        print("👋 Tạm biệt!")
        break

    elif cmd == "shuffle":
        song = random.choice(songs)
        play_song(os.path.join(SONG_DIR, song))

    elif cmd == "repeat":
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1)
            print("🔁 Lặp lại bài hiện tại.")
        else:
            print("⚠️ Chưa có bài nào đang phát.")

    elif cmd.startswith("vol "):
        try:
            vol = float(cmd.split()[1])
            pygame.mixer.music.set_volume(max(0, min(1, vol)))
            print(f"🔊 Âm lượng: {vol}")
        except:
            print("⚠️ Cú pháp sai! Gõ: vol 0.5 (ví dụ)")

    elif cmd.isdigit() and 1 <= int(cmd) <= len(songs):
        song = songs[int(cmd)-1]
        play_song(os.path.join(SONG_DIR, song))

    else:
        keyword = no_accent_vietnamese(cmd)
        found = [s for s in songs if keyword in no_accent_vietnamese(s.lower())]
        if found:
            play_song(os.path.join(SONG_DIR, found[0]))
        else:
            print("❌ Không tìm thấy bài hát phù hợp.")
