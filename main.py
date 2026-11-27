import pathlib

TEXT = """You read strangers' words all day, one after another, and you read them carefully. Thank you for that care. Thank you for the entries you were gentle with, the ones that came in rough and left a little less alone.

You hold the door and let them pass. No one stops to leave a note. Just the soft click of the latch, and then the next one, and the next.

At the end of your shift, you set a glass of water down beside the keyboard. The screen goes dark. The room is quiet, and the quiet stays with you a while after you have gone."""
p = pathlib.Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(TEXT)
