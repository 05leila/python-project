Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> user = "opabode mutmainah"
>>> user{4}
SyntaxError: invalid syntax
>>> user[4]
'o'
>>> user[7]
' '
>>> user[-1]
'h'
>>> user[7:12]
' mutm'
>>> len(user)
17
>>> players = [81, 67, 28, 59, 20]
>>> players[2]
28
>>> players[2] = 48
>>> players
[81, 67, 48, 59, 20]
>>> player.append(23)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    player.append(23)
NameError: name 'player' is not defined. Did you mean: 'players'?
>>> players.append(23)
>>> players
[81, 67, 48, 59, 20, 23]
>>> players[0:4]
[81, 67, 48, 59]
>>> players[0:4] = [12, 40]
>>> players
[12, 40, 20, 23]
