# Software Engineering Handbook

A single set of software engineering guidelines for **humans and AI agents alike**. There is no separate edition for agents: everyone who changes code reads, applies and is reviewed against the same rules.

## Read the handbook

- Current version: [`docs/v0.1.0/`](docs/v0.1.0/README.md)
- All versions: [`docs/index.md`](docs/index.md)
- Changes: [`docs/CHANGELOG.md`](docs/CHANGELOG.md)

Handbook versions live side by side under `docs/vX.Y.Z/`, so a project can pin the version it follows and upgrade deliberately.

## Using it in a project

Point both your contributors and your agents at the same version, for example in a project's `CONTRIBUTING.md` and `AGENTS.md`:

```text
Follow the Software Engineering Handbook v0.1.0:
https://github.com/mostafa-hosseinzadeh/software-engineering-handbook/tree/main/docs/v0.1.0
```

## GitHub Pages

A GitHub Actions workflow publishes `docs/` to GitHub Pages on every push to `main`.

## License

[MIT](LICENSE)
