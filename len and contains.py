#Build a class Library with a list of book titles.
# Implement __len__ (number of books), __contains__ (check if a title is in the library), and __str__ (returns 'Library with N books').
# Test all three methods including bool() on an empty library.
from operator import contains


class Books:
    def __init__(self,l=[]):
        self.l=l
    def __len__(self):
        return len(self.l)
    def __contains__(self, item):
        return item in self.l
b1=Books({"ss":2, "ii":4})

print(len(b1))
print("ss" in b1)





# class Playlist:
#     def __init__(self, name):
#         self.name   = name
#         self._songs = []
#     def add(self, song):
#         self._songs.append(song)
#     def __str__(self):
#         return f'Playlist: {self.name} ({len(self)} songs)'
#     def __len__(self):
#         return len(self._songs)       # delegate to list's len
#     def __contains__(self, song):
#         return song in self._songs
# p = Playlist('Chill Mix')
# p.add('Lo-Fi Beat')
# p.add('Ambient Flow')
# p.add('Rainy Day')
# print(len(p))                      # 3
# print('Lo-Fi Beat' in p)           # True
# print('Heavy Metal' in p)          # False print(bool(p))                     # True  (len > 0)
# empty = Playlist('Empty')
# print(bool(empty))                 # False  (len == 0) print(str(p))