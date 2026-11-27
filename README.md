<!-- start elevator-pitch -->
# Ubuntu Studio Documentation

Sphinx documentation for **Ubuntu Studio** seeding architecture, creative workflows, desktop environment, and live system packaging, built on the [furo-embeded](https://github.com/brucekomike/furo-embeded) template.

## Sources

- **Seeding Repository**: [`~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio`](https://git.launchpad.net/~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio) (branch: `tenacious`)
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
