# Encode lessons in structure

When you write the same instruction a second time, or a correction comes back, encode it as a lint, flag, runtime check or script instead of more text. `scripts/gate.py` and `scripts/lint_prose.py` are the model: the rule runs and fails with a message that names the fix.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure.
