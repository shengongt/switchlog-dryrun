# Releasing switchlog

1. Set the same version in pyproject.toml, snapcraft.yaml and rockcraft.yaml.
2. Release a candidate first: tag vX.Y.ZrcN on main and push the tag.
3. The release workflow builds the wheel, snap and rock, runs the rock and checks /health, then publishes the wheel to TestPyPI through trusted publishing (environment `testpypi`, v tags only) and the rock to ghcr.io/<owner>/switchlog:<version>.
4. Check the TestPyPI page and install the candidate with uvx before a final release.

Versions on PyPI can never be reused, so a mistake means a new version number.
