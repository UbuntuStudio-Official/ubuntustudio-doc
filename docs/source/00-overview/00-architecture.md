# Seeding Architecture

Ubuntu Studio defines its default package selection, metapackages, snaps, and ISO image contents through **seeds** managed in the [`ubuntustudio` Ubuntu Seeds repository](https://git.launchpad.net/~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio). This documentation build is generated from the {{ seed_branch }} ref. As described in the [Ubuntu Seed Management documentation](https://ubuntu.com/project/docs/contributors/advanced/seed-management/) and [Ubuntu Seeds overview](https://ubuntu.com/project/docs/how-ubuntu-is-made/concepts/seeds/), Germinate parses these plain-text seed files to resolve dependencies and generate metapackages and image manifests.

## Seed Hierarchy (`STRUCTURE`)

The `STRUCTURE` file declares how Ubuntu Studio seeds inherit from
platform.{{ seed_platform }} and from each other. The exact version-specific
`STRUCTURE` and seed file contents are included in the generated
[seed source snapshot](../zz-generated/seed-snapshot.md). It records the Git
ref and commit used for this build, so maintenance branches and backports remain
auditable.

## Seed Syntax Conventions

- `* package` — Hard dependency (required in the seed / metapackage).
- `* (package)` — Recommended / optional dependency (parentheses allow removal without breaking the metapackage).
- `* !package` — Blacklisted package (explicitly excluded from resolution).
- `* snap:name` — Snap package pre-seeded into the image.
- `# comment` — Inline rationale, Launchpad bug references (`LP: #...`), or deprecation notes.
