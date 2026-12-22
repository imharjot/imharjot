# Contribution list maintenance

The profile refreshes hourly at 17 minutes past the hour, and can also be refreshed
from **Actions → Update OSS contributions → Run workflow**. GitHub schedules can be
delayed, so this is a periodic refresh rather than an instant merge webhook.

The workflow discovers public PRs authored by `imharjot`, then reads each PR's
current status directly. Repositories owned by `imharjot` and private repositories
are excluded.

Three marker regions in `README.md` are generated. Everything else is hand-written.

| Region | Content |
| --- | --- |
| `OSS:COUNTS` | Merged pull requests and projects, linked to the GitHub search |
| `OSS:KINDS` | The "What I fixed" table: kind of fix, languages and up to five projects per row |
| `OSS:PROJECTS` | Every project with a merged PR, grouped by the repository's main language |

Keep the markers intact. `contributions.json` holds friendly project names and which
languages share a row. A new project uses its repository name by default.

Each merged PR is sorted into one row of the "What I fixed" table. The first match wins:

1. `kind_overrides`: a row chosen by hand, for `owner/repo#123` or a whole `owner/repo`
2. `kinds[].title`: words in the PR title, tried in the order the kinds are listed
3. `kinds[].topics`: topics set on the repository
4. `default_kind`

Titles that start with `docs`, `chore`, `ci`, `test` or `build` are left out. If a PR
lands in the wrong row, add one line to `kind_overrides`.

The film at the top is a pre-rendered file in `assets/`: `zoom.avif`, a smaller
`zoom-small.avif` for phones, and `zoom-still.webp` for reduced motion or browsers
without AVIF. The hourly refresh never changes them.

The updater uses the built-in, repository-scoped `GITHUB_TOKEN`. No personal token
or additional secret is needed. Automatic updates are committed by GitHub Actions.
Only changed lists create a commit; an hourly check does not create an activity
commit. API failures, incomplete search results, missing markers and concurrent
README edits fail the run instead of replacing the profile with partial data.

GitHub search returns at most 1,000 PRs per query. The updater fails visibly if that
limit is exceeded instead of silently dropping contributions. GitHub may disable
scheduled workflows after 60 days without repository activity; if that happens,
re-enable this workflow in the Actions tab. No empty keepalive commits are created.

To test locally:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/update_contributions.py --check
```

`--write` refreshes the local README. An optional `GH_TOKEN` environment variable
raises API rate limits for local checks. `--publish` is intended for this profile's
Actions context and updates the current remote README using its content SHA.
