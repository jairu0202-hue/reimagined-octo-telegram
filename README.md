# dev-journal

A tiny, dependency-free command-line journal for developers.

Write down what you learned, what broke, and what you fixed — in plain
Markdown files you own. No account, no database, no tracking.

## Why

Developers solve the same problems twice because the first solution was
never written down. `dev-journal` makes writing it down take five seconds.

## Install

Requires Python 3.10+. There is nothing to install:

```bash
git clone https://github.com/jairu0202-hue/reimagined-octo-telegram.git
cd reimagined-octo-telegram
```

## Usage

Add an entry:

```bash
python -m dev_journal add "Fixed the CORS error by allowing the dev origin"
python -m dev_journal add --tag git "git stash pop restores stashed changes"
```

List recent entries:

```bash
python -m dev_journal list
python -m dev_journal list --limit 5
```

Search your journal:

```bash
python -m dev_journal search cors
python -m dev_journal search --tag git
```

Entries are stored as Markdown in `~/.dev-journal/journal.md` by default.
Set `DEV_JOURNAL_HOME` to use a different folder.

## Development

Run the tests (standard library only):

```bash
python -m unittest discover -s tests -v
```

## Roadmap

- [ ] Export entries to a single HTML page
- [ ] Weekly summary of what you learned
- [ ] Optional sync through a private Git repository

## License

MIT — see [LICENSE](LICENSE).

## Example session

```bash
$ python -m dev_journal add --tag git "git stash pop restores stashed changes"
Saved: git stash pop restores stashed changes

$ python -m dev_journal add --tag web "CORS errors often mean the dev origin is not allowed"
Saved: CORS errors often mean the dev origin is not allowed

$ python -m dev_journal search git
2026-12-13 23:42 [git]  git stash pop restores stashed changes

$ python -m dev_journal list --limit 5
2026-12-13 23:42 [git]  git stash pop restores stashed changes
2026-12-13 23:43 [web]  CORS errors often mean the dev origin is not allowed
```
