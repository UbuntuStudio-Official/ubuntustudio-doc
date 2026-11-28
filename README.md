<!-- start elevator-pitch -->
# Ubuntu Studio Documentation

Sphinx documentation for **Ubuntu Studio** seeding architecture, creative workflows, desktop environment, and live system packaging, built on the [furo-embeded](https://github.com/brucekomike/furo-embeded) template.

## Sources

- **Seeding Repository**: [`~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio`](https://git.launchpad.net/~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio); version refs are configured in `docs/versions.json`.
- **Ubuntu Seed Management**: [Ubuntu Project Documentation — Seed management](https://ubuntu.com/project/docs/contributors/advanced/seed-management/)
- **Ubuntu Studio Official Site**: [ubuntustudio.org](https://ubuntustudio.org/)
<!-- end elevator-pitch -->

## Local Build

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r docs/requirements.txt
cd docs && make html
```

The build reads `docs/versions.json`. `docs_ref` selects a branch in this docs
repository; `seed_ref` selects the matching branch or tag in the Ubuntu Studio
seeds repository. Each docs branch is built under `docs/build/html/<version>/`
and includes a source snapshot of `STRUCTURE` and seed files at the exact
resolved commit. The root `docs/build/html/index.html` lists the generated
versions.

For a local maintenance branch (for example, one containing security fixes or
backports), set `seed_ref` in `docs/versions.json` to that branch or tag and
build against the local seeds checkout:

```bash
cd docs
UBUNTUSTUDIO_SEEDS_REPOSITORY=/path/to/ubuntustudio-seeds make html
```

The branch must contain committed changes. To build that maintenance ref in CI,
it must also be available from a Git remote the runner can access; an unpushed
local branch is only available to local builds.

The initial docs branches are `noble`, `resolute`, and `stonking`; `main` remains
the development docs branch. GitHub Actions builds from `main` as the aggregator
when any of those branches changes, fetching the complete branch history to
assemble the versioned site. Push release docs branches to the official
repository before expecting them in the deployed site.
For local branch work in a different checkout, set
`UBUNTUSTUDIO_DOCS_REPOSITORY=/path/to/ubuntustudio-doc`; committed local branch
refs can be built before they are pushed.
