# copier-project

[**Copier**][copier] template for software projects with modern tooling

[![Copier][copier-badge]][copier]
[![License](https://img.shields.io/github/license/smkent/copier-project)](https://github.com/smkent/copier-project/blob/main/LICENSE)
[![PyPI](https://img.shields.io/pypi/v/copier-project)](https://pypi.org/project/copier-project/)
[![Python](https://img.shields.io/pypi/pyversions/copier-project)](https://pypi.org/project/copier-project/)
[![GitHub stars](https://img.shields.io/github/stars/smkent/copier-project?style=social)](https://github.com/smkent/copier-project)

## Quick start

Install required software:

- [**mise-en-place**][mise]: `curl https://mise.run | sh` or
  [alternate installation method][mise-installation]
- [**Copier**][copier]: `mise use -g copier` or `uv tool install copier`

Create a new project from the template:

```sh
copier copy "gh:smkent/copier-project" /new/project/path
```

**[For more details, see the documentation!][docs-usage]**

## Variants and features

The **Generic** project variant is a language-agnostic project template with
tools and optional features common to all project variants:

* **Development toolchain management** with [**mise-en-place**][mise]

    [![mise][mise-badge]][mise]

* **[pre-commit][pre-commit] compatible git hooks** with [**prek**][prek] and
  [**GitHub Actions**][github-actions] CI workflow

    [![prek][prek-badge]][prek]
    [![github-actions-badge][github-actions-badge]][github-actions]

* **Contribution terms** including selectable LLM use policy, with
  [**commit-check**][commit-check] for commit message checks

    [![commit-check][commit-check-badge]][commit-check]

* **Update automation** with [**`copier update`**][copier-update] and
  [**Renovate**][renovate]

    [![Copier][copier-badge]][copier-update]
    [![renovate][renovate-badge]][renovate]

* **Docker container image**, with [**ghcr.io**][ghcr-docs] release automation
  via [**GitHub Actions**][github-actions]

    [![ghcr-badge][ghcr-badge]][ghcr-docs]

* **Project documentation** built with [**Zensical**][zensical] and
  automatic deployment to [**GitHub Pages**][github-pages]

    [![zensical-badge][zensical-badge]][zensical]
    [![github-pages-badge][github-pages-badge]][github-pages]

### Python

The **Python** project variant adds Python-specific tools and optional features:

* [Astral][astral] toolset: [**uv**][uv], [**ruff**][ruff], and [**ty**][ty]

    [![uv][uv-badge]][uv]
    [![ruff][ruff-badge]][ruff]
    [![ty][ty-badge]][ty]

* [**PyPI package**][pypi] release automation via
  [**GitHub Actions**][github-actions]

    [![pypi-badge][pypi-badge]][pypi]

* [**pytest**][pytest] test framework with [**codecov.io**][codecovio] support

    [![pytest-badge][pytest-badge]][pytest]
    [![codecovio-badge][codecovio-badge]][codecovio]

## Credits

This template was inspired by [pawamoy/copier-uv][copier-uv] and
[ritwiktiwari/copier-astral][copier-astral] -- Thanks!

## License

Copyright (C) 2026 Stephen Kent and contributors

Licensed under the MIT License
([`MIT`](https://github.com/smkent/copier-project/blob/main/LICENSE)).

[astral]: https://astral.sh
[codecovio-badge]: https://img.shields.io/badge/Codecov-F01F7A?logo=codecov&logoColor=white&labelColor=grey
[codecovio]: https://codecov.io
[commit-check-badge]: https://commit-check.com/badge.svg
[commit-check]: https://commit-check.com
[copier-astral]: https://ritwiktiwari.github.io/copier-astral/
[copier-badge]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-purple.json
[copier-update]: https://copier.readthedocs.io/en/stable/updating/
[copier-uv]: https://pawamoy.github.io/copier-uv/
[copier]: https://copier.readthedocs.io
[docs-usage]: https://smkent.github.io/copier-project/requirements/
[ghcr-badge]: https://img.shields.io/badge/registry-ghcr.io-181717?logo=docker&logoColor=white&labelColor=gray
[ghcr-docs]: https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry
[github-actions-badge]: https://img.shields.io/badge/GitHub%20Actions-181717?logo=github-actions&logoColor=white&labelColor=gray
[github-actions]: https://github.com/features/actions
[github-pages-badge]: https://img.shields.io/badge/docs-GitHub%20Pages-181717?logo=github&logoColor=white&labelColor=gray
[github-pages]: https://pages.github.com
[mise-badge]: https://mise-versions.jdx.dev/badge.svg
[mise-installation]: https://mise.jdx.dev/installing-mise.html
[mise]: https://mise.jdx.dev
[pre-commit]: https://pre-commit.com/
[prek-badge]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge-v0.json
[prek]: https://prek.j178.dev/
[pypi-badge]: https://img.shields.io/badge/PyPI-3775A9?logo=pypi&logoColor=white&labelColor=grey
[pypi]: https://pypi.org
[pytest-badge]: https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white&labelColor=grey
[pytest]: https://docs.pytest.org
[renovate-badge]: https://img.shields.io/badge/renovate-enabled-brightgreen.svg?logo=renovate&logoColor=white
[renovate]: https://docs.renovatebot.com/
[ruff-badge]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json
[ruff]: https://docs.astral.sh/ruff/
[ty-badge]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ty/main/assets/badge/v0.json
[ty]: https://docs.astral.sh/ty/
[uv-badge]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json
[uv]: https://docs.astral.sh/uv/
[zensical-badge]: https://img.shields.io/badge/docs-Zensical-FFA656?logo=zensical
[zensical]: https://zensical.org/
