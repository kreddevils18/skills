# Encode lessons in structure

When you catch yourself writing the same instruction a second time, or a correction comes back, encode the rule as a lint, a metadata check, a runtime check or a script instead of more text. `scripts/gate.py`, `scripts/metadata.py` and `scripts/lint_prose.py` are the model: the rule runs and fails with a message that names the fix.

- If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode.
- If the fix is structural, use only the structural fix. The instruction is the symptom.

The sign you skipped this: the same correction in a third session, and a new paragraph in a playbook each time.
