HOSTL repository-size cleanup

- Removed public/index.html.orig, a redundant full-size editor backup.
- Deduplicated repeated embedded image data: each repeated image is now stored once and shared by its existing references.
- Preserved image bytes and game logic; no game mechanics were intentionally changed.
