from pathlib import Path

line = "I die during your movie's climax because after buffering your ex's wedding photos all day, even I need one dramatic exit."
Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
