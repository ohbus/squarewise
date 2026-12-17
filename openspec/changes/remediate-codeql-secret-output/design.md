## #106

The existing standard-library generator remains the only implementation. It
serializes the requested format into a same-directory temporary file, restricts
that file to mode `0600`, and atomically replaces the requested output path.
The CLI reports only the output path; write errors go to stderr and return one.
The generated default path is ignored by Git and shell-loading guidance avoids
echoing its values.

## Risk, compatibility and rollback

The intentional compatibility change is that stdout no longer contains secret
values; callers must read the reported file or pass its values through a secret
manager. Rollback is a scoped revert of this change, but doing so would restore
the CodeQL finding and secret leakage risk.
