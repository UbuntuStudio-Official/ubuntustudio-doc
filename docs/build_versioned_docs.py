#!/usr/bin/env python3
"""Build versioned documentation sites from docs branches and seed refs."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from io import BytesIO
from pathlib import Path
from typing import Any


DOCS_ROOT = Path(__file__).resolve().parent
DEFAULT_SEEDS_REPOSITORY = (
    "https://git.launchpad.net/~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio"
)


def run(
    command: list[str],
    *,
    cwd: Path | None = None,
    capture: bool = False,
    env: dict[str, str] | None = None,
) -> str:
    result = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
    )
    return result.stdout.strip() if capture else ""


def load_versions() -> list[dict[str, Any]]:
    with (DOCS_ROOT / "versions.json").open(encoding="utf-8") as stream:
        versions = json.load(stream)

    if not versions:
        raise ValueError("docs/versions.json must contain at least one version")

    slugs: set[str] = set()
    default_count = 0
    for version in versions:
        slug = version.get("slug", "")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", slug):
            raise ValueError(f"invalid version slug: {slug!r}")
        if slug in slugs:
            raise ValueError(f"duplicate version slug: {slug}")
        slugs.add(slug)
        if not version.get("title") or not version.get("docs_ref"):
            raise ValueError(f"version {slug!r} needs title and docs_ref")
        default_count += bool(version.get("default"))

    if default_count != 1:
        raise ValueError("exactly one version in docs/versions.json must set default=true")
    return versions


def resolve_local_revision(repository: Path, ref: str) -> str:
    remotes = run(["git", "-C", str(repository), "remote"], capture=True).splitlines()
    candidates = [ref, *(f"{remote}/{ref}" for remote in remotes)]
    for candidate in candidates:
        result = subprocess.run(
            ["git", "-C", str(repository), "rev-parse", "--verify", f"{candidate}^{{commit}}"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    raise ValueError(
        f"Git ref {ref!r} was not found as a local branch/tag or under "
        f"any configured remote in {repository}"
    )


def repository_remote(repository: Path) -> str:
    remotes = run(["git", "-C", str(repository), "remote"], capture=True).splitlines()
    if not remotes:
        raise ValueError(f"no Git remotes configured in {repository}")
    remote = "origin" if "origin" in remotes else remotes[0]
    return run(["git", "-C", str(repository), "remote", "get-url", remote], capture=True)


def checkout_git_ref(repository: str | Path, ref: str, destination: Path) -> str:
    """Export a branch/tag from a local checkout, or shallow-clone it from a remote."""
    source_path = Path(repository).expanduser()
    if source_path.is_dir():
        try:
            revision = resolve_local_revision(source_path, ref)
        except ValueError:
            source = repository_remote(source_path)
        else:
            archive = subprocess.run(
                ["git", "-C", str(source_path), "archive", "--format=tar", revision],
                check=True,
                stdout=subprocess.PIPE,
            ).stdout
            destination.mkdir(parents=True, exist_ok=True)
            with tarfile.open(fileobj=BytesIO(archive), mode="r:") as source_archive:
                source_archive.extractall(destination, filter="data")
            return revision
    else:
        source = str(repository)

    run(
        [
            "git", "clone", "--depth", "1", "--single-branch", "--branch", ref,
            source, str(destination),
        ]
    )
    return run(["git", "-C", str(destination), "rev-parse", "HEAD"], capture=True)


def seed_source_snapshot(
    version: dict[str, Any],
    seeds_repository: str,
    checkout: Path,
) -> tuple[str, str, str]:
    """Export one committed branch/tag, allowing local repositories as sources."""
    ref = version["seed_ref"]
    revision = checkout_git_ref(seeds_repository, ref, checkout)

    structure_path = checkout / "STRUCTURE"
    if not structure_path.is_file():
        raise ValueError(f"seed ref {ref!r} does not contain a top-level STRUCTURE file")
    structure = structure_path.read_text(encoding="utf-8")
    platform_match = re.search(r"^\s*include\s+platform\.([\w.-]+)\s*$", structure, re.MULTILINE)
    platform_codename = platform_match.group(1) if platform_match else ref
    return revision, structure, platform_codename


def code_block(text: str) -> list[str]:
    max_backticks = max((len(match) for match in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, max_backticks + 1)
    return [fence + "text", text.rstrip(), fence]


def write_seed_snapshot(
    source: Path,
    version: dict[str, Any],
    docs_revision: str,
    revision: str,
    structure: str,
    checkout: Path,
) -> None:
    generated = source / "zz-generated"
    generated.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Seed source snapshot",
        "",
        f"This page is generated from the `{version['seed_ref']}` ref of the Ubuntu Studio seed repository.",
        f"Version: **{version['title']}**  ",
        f"Docs branch `{version['docs_ref']}` commit: `{docs_revision}`  ",
        f"Seed commit: `{revision}`",
        "",
        "The files below are copied from this exact Git revision. This snapshot is the version-specific source of truth for seed contents, including backports and maintenance patches present in the selected ref.",
        "",
        "## `STRUCTURE`",
        "",
        *code_block(structure),
    ]

    seed_names = {
        line.partition(":")[0].strip()
        for line in structure.splitlines()
        if ":" in line and not line.lstrip().startswith("#")
    }
    top_level_seed_files = sorted(
        checkout / name for name in seed_names if (checkout / name).is_file()
    )
    for path in top_level_seed_files:
        content = path.read_text(encoding="utf-8", errors="replace")
        lines.extend(["", f"## `{path.name}`", "", *code_block(content)])

    (generated / "seed-snapshot.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    index = source / "index.md"
    index_text = index.read_text(encoding="utf-8")
    index_text = index_text.replace(
        "::::\n\n```{toctree}",
        "::::\n\nVersion-specific [seed source snapshot](zz-generated/seed-snapshot.md), generated from the selected Git ref.\n\n```{toctree}",
        1,
    )
    index_text = index_text.rstrip() + (
        "\n\n```{toctree}\n:hidden:\n:caption: Generated seed source\n\n"
        "zz-generated/seed-snapshot\n```\n"
    )
    index.write_text(index_text, encoding="utf-8")


def render_version(
    version: dict[str, Any],
    versions: list[dict[str, Any]],
    seeds_repository: str,
    docs_repository: str | Path,
    output: Path,
) -> dict[str, Any]:
    slug = version["slug"]
    with tempfile.TemporaryDirectory(prefix=f"ubuntustudio-docs-{slug}-") as temporary:
        temporary_root = Path(temporary)
        docs_checkout = temporary_root / "docs-repository"
        docs_revision = checkout_git_ref(docs_repository, version["docs_ref"], docs_checkout)
        source = docs_checkout / "docs" / "source"
        if not source.is_dir():
            raise ValueError(
                f"docs ref {version['docs_ref']!r} does not contain docs/source"
            )
        version_file = docs_checkout / "docs" / "version.json"
        if not version_file.is_file():
            raise ValueError(
                f"docs ref {version['docs_ref']!r} does not contain docs/version.json"
            )
        with version_file.open(encoding="utf-8") as stream:
            branch_metadata = json.load(stream)
        seed_ref = branch_metadata.get("seed_ref")
        if not seed_ref:
            raise ValueError(
                f"docs/version.json on {version['docs_ref']!r} must define seed_ref"
            )
        build_version = {**version, "seed_ref": seed_ref}

        checkout = temporary_root / "seeds"
        revision, structure, platform_codename = seed_source_snapshot(
            build_version, seeds_repository, checkout
        )
        write_seed_snapshot(source, build_version, docs_revision, revision, structure, checkout)

        environment = os.environ.copy()
        environment.update(
            {
                "UBUNTUSTUDIO_DOC_VERSION": slug,
                "UBUNTUSTUDIO_DOC_VERSION_TITLE": version["title"],
                "UBUNTUSTUDIO_DOC_SOURCE_BRANCH": version["docs_ref"],
                "UBUNTUSTUDIO_SEED_REF": seed_ref,
                "UBUNTUSTUDIO_SEED_COMMIT": revision,
                "UBUNTUSTUDIO_SEED_PLATFORM": platform_codename,
                "UBUNTUSTUDIO_DOC_VERSIONS": json.dumps(versions),
            }
        )
        destination = output / slug
        run(
            [
                sys.executable, "-m", "sphinx", "-E", "-a", "-b", "html",
                "-c", str(source), str(source), str(destination),
            ],
            cwd=DOCS_ROOT,
            env=environment,
        )
        return build_version


def write_root_index(output: Path, versions: list[dict[str, Any]]) -> None:
    output.mkdir(parents=True, exist_ok=True)
    default_version = next(version for version in versions if version.get("default"))
    default_slug = json.dumps(default_version["slug"]).replace("<", "\\u003c")
    default_title = json.dumps(default_version["title"]).replace("<", "\\u003c")
    favicon_path = html.escape(f"{default_version['slug']}/_static/favicon.png", quote=True)
    rows = []
    for version in versions:
        slug = html.escape(version["slug"], quote=True)
        title = html.escape(version["title"])
        docs_ref = html.escape(version["docs_ref"])
        seed_ref = html.escape(version["seed_ref"])
        current = " <strong>(default)</strong>" if version.get("default") else ""
        rows.append(
            f'<li><a href="{slug}/index.html">{title}</a> '
            f'<code>docs branch: {docs_ref}</code> · <code>seed ref: {seed_ref}</code>{current}</li>'
        )

    page = f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark light">
  <link rel="icon" type="image/png" href="{favicon_path}">
  <style>
    :root {{
      color-scheme: dark light;
      --page-bg: #121417;
      --surface-bg: #1c2128;
      --text: #e6edf3;
      --muted: #9da7b3;
      --border: #39414b;
      --link: #80bfff;
    }}
    :root[data-theme="dark"] {{ color-scheme: dark; }}
    :root[data-theme="light"] {{
      color-scheme: light;
      --page-bg: #ffffff;
      --surface-bg: #f6f8fa;
      --text: #1f2328;
      --muted: #59636e;
      --border: #d0d7de;
      --link: #0969da;
    }}
    html, body {{ min-height: 100%; background: var(--page-bg); color: var(--text); }}
    body {{ font: 16px/1.5 system-ui, sans-serif; margin: 3rem auto; max-width: 52rem; padding: 0 1.25rem; }}
    a {{ color: var(--link); }}
    li {{ margin: .75rem 0; }}
    .theme-control {{ display: flex; align-items: center; gap: .6rem; margin-bottom: 1.5rem; }}
    .theme-control label {{ color: var(--muted); }}
    .theme-control select {{
      border: 1px solid var(--border);
      border-radius: .35rem;
      padding: .35rem .55rem;
      background: var(--surface-bg);
      color: var(--text);
      font: inherit;
    }}
    .theme-control select:focus-visible {{ outline: 2px solid var(--link); outline-offset: 2px; }}
    code {{ border-radius: .25rem; padding: .1rem .3rem; background: var(--surface-bg); color: var(--text); }}
    .redirect-notice {{ color: var(--muted); }}
    button {{
      border: 1px solid var(--border);
      border-radius: .35rem;
      padding: .35rem .65rem;
      background: var(--surface-bg);
      color: var(--text);
      font: inherit;
      cursor: pointer;
    }}
    button:hover {{ border-color: var(--link); }}
  </style>
  <script>
    (() => {{
      const root = document.documentElement;
      const storageKey = "ubuntustudio-doc-theme";
      const validPreferences = ["system", "dark", "light"];
      const media = window.matchMedia
        ? window.matchMedia("(prefers-color-scheme: dark)")
        : null;
      let preference = "system";

      try {{
        const saved = localStorage.getItem(storageKey);
        if (validPreferences.includes(saved)) preference = saved;
      }} catch (_) {{}}

      const syncControl = () => {{
        const control = document.getElementById("theme-choice");
        if (control) control.value = preference;
      }};
      const systemTheme = () => media && media.matches ? "dark" : "light";
      const applyTheme = (theme) => {{
        root.dataset.theme = theme;
        root.style.colorScheme = theme;
        syncControl();
      }};
      const applySystemTheme = () => {{
        if (preference === "system") applyTheme(systemTheme());
      }};

      // Keep the first frame dark when there is no saved user choice.
      applyTheme(preference === "system" ? "dark" : preference);
      if (media) {{
        const onSystemChange = () => {{
          if (window.requestAnimationFrame) {{
            window.requestAnimationFrame(() => window.requestAnimationFrame(applySystemTheme));
          }} else {{
            applySystemTheme();
          }}
        }};
        if (media.addEventListener) media.addEventListener("change", onSystemChange);
        else if (media.addListener) media.addListener(onSystemChange);
        onSystemChange();
      }}

      document.addEventListener("change", (event) => {{
        const control = event.target;
        if (!control || control.id !== "theme-choice" || !validPreferences.includes(control.value)) return;
        preference = control.value;
        try {{
          if (preference === "system") localStorage.removeItem(storageKey);
          else localStorage.setItem(storageKey, preference);
        }} catch (_) {{}}
        applyTheme(preference === "system" ? systemTheme() : preference);
      }});

      window.addEventListener("storage", (event) => {{
        if (event.key !== storageKey && event.key !== null) return;
        preference = validPreferences.includes(event.newValue) ? event.newValue : "system";
        applyTheme(preference === "system" ? systemTheme() : preference);
      }});
      document.addEventListener("DOMContentLoaded", syncControl);
    }})();
  </script>
  <title>Ubuntu Studio Documentation — versions</title>
</head>
<body>
  <div class="theme-control">
    <label for="theme-choice">Appearance</label>
    <select id="theme-choice" aria-label="Color theme">
      <option value="system">System</option>
      <option value="dark">Dark</option>
      <option value="light">Light</option>
    </select>
  </div>
  <h1>Ubuntu Studio Documentation</h1>
  <p>Choose a version. Each documentation build includes a snapshot of the seed files from its configured Git ref.</p>
  <p id="redirect-status" class="redirect-notice" role="status" aria-live="polite" hidden></p>
  <button id="cancel-redirect" type="button" hidden>Stay on this page</button>
  <ul>{''.join(rows)}</ul>
  <script>
    (() => {{
      const defaultVersion = {default_slug};
      const defaultTitle = {default_title};
      const supportedLanguages = ["en"];
      const preferences = Array.isArray(navigator.languages) && navigator.languages.length
        ? navigator.languages
        : [navigator.language || "en"];
      let selectedLanguage = null;

      for (const preference of preferences) {{
        const primary = String(preference).replace(/_/g, "-").split("-")[0].toLowerCase();
        if (supportedLanguages.includes(primary)) {{
          selectedLanguage = primary;
          break;
        }}
      }}

      const language = selectedLanguage || "en";
      document.documentElement.lang = language;
      const status = document.getElementById("redirect-status");
      const cancel = document.getElementById("cancel-redirect");
      let secondsRemaining = 10;
      if (status) status.hidden = false;
      if (cancel) cancel.hidden = false;
      if (status) {{
        const languageText = selectedLanguage
          ? "English selected from browser language preferences."
          : "No matching translation is available; falling back to English.";
        status.textContent = languageText + " Opening " + defaultTitle + " in " + secondsRemaining + " seconds.";
      }}

      const countdown = window.setInterval(() => {{
        secondsRemaining -= 1;
        if (secondsRemaining <= 0) {{
          window.clearInterval(countdown);
          return;
        }}
        if (status) status.textContent = "Opening " + defaultTitle + " in " + secondsRemaining + " seconds.";
      }}, 1000);
      const redirect = window.setTimeout(() => {{
        window.location.replace(defaultVersion + "/index.html");
      }}, 10000);

      if (cancel) cancel.addEventListener("click", () => {{
        window.clearTimeout(redirect);
        window.clearInterval(countdown);
        cancel.hidden = true;
        if (status) status.textContent = "Automatic redirect canceled. Choose a documentation version below.";
      }});
    }})();
  </script>
</body>
</html>
"""
    (output / "index.html").write_text(page, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DOCS_ROOT / "build" / "html")
    parser.add_argument(
        "--seeds-repository",
        default=os.environ.get("UBUNTUSTUDIO_SEEDS_REPOSITORY", DEFAULT_SEEDS_REPOSITORY),
        help="seed repo URL or local Git checkout (local branches/tags are supported)",
    )
    parser.add_argument(
        "--docs-repository",
        default=os.environ.get("UBUNTUSTUDIO_DOCS_REPOSITORY", str(DOCS_ROOT.parent)),
        help="docs Git checkout containing the configured docs_ref branches",
    )
    args = parser.parse_args()

    versions = load_versions()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    built_versions = []
    for version in versions:
        print(
            f"Building {version['title']} from docs branch {version['docs_ref']}...",
            flush=True,
        )
        built_versions.append(
            render_version(version, versions, args.seeds_repository, args.docs_repository, output)
        )
    write_root_index(output, built_versions)
    print(f"Versioned site written to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
