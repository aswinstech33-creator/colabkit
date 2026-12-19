import re

RULES = [
    (r"FileNotFoundError",
     "Python can't find that file. In Colab, upload it with the folder icon on the left, "
     "then use the exact name shown there (case matters)."),
    (r"No module named 'Bio'",
     "Biopython isn't installed. Run `%pip install biopython` in a cell, then retry."),
    (r"No module named '(\w+)'",
     "That library isn't installed. Run `%pip install <name>` in a cell, then retry."),
    (r"IndexError",
     "You asked for a position that doesn't exist. Sequences start at index 0 "
     "and the last valid index is len(seq) - 1."),
    (r"TypeError.*str.*int|TypeError.*int.*str",
     "You mixed text and numbers. Convert with str() or int() first."),
    (r"KeyError",
     "That key isn't in the dictionary. Print the dictionary's keys to see what exists. "
     "Common in DNA code: a base like 'N' that your lookup table doesn't include."),
    (r"NameError",
     "Python doesn't know that name. Check spelling, and make sure the cell that "
     "creates it has been run."),
    (r"UnicodeDecodeError",
     "The file isn't plain text in the encoding Python expected. "
     "Try open(path, encoding='latin-1')."),
    (r"ValueError.*(sequence|seq)",
     "Your sequence may contain a character that isn't a valid base. "
     "Try seq = seq.strip().upper() and check for spaces or newlines."),
    (r"SyntaxError",
     "Python can't read that line. Look for a missing colon, bracket, or quote "
     "on the line shown, or the one just above it."),
]

def _explain(shell, etype, evalue, tb, tb_offset=None):
    msg = f"{etype.__name__}: {evalue}"
    for pattern, fix in RULES:
        if re.search(pattern, msg):
            print(f"[colabkit] {fix}\n")
            break
    shell.showtraceback((etype, evalue, tb), tb_offset=tb_offset)

def load_ipython_extension(ip):
    ip.set_custom_exc((Exception,), _explain)

def unload_ipython_extension(ip):
    ip.set_custom_exc((), None)
