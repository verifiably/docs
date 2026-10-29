# Effects contract (synthetic test fixture, revision 2)
The coordinator orders filesystem changes for a calling application.
A refused operation preserves a file another writer has changed.
A committed operation is never rolled back by recovery.
Recovery reads the current disk before deciding what remains to do.
A halted operation requires an explicit operator decision before another attempt.
