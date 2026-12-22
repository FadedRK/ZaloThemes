# ZaloThemes

A community theme library and DIY documentation hub for ZolaRK / ZolaCN.

**Separate from the ZolaCN code repository.** This project hosts theme packs, previews, tutorials, specifications, and community contributions.

> **Implementation status (2026-12):** The current public ZolaCN README and `dylib/ZolaTheme.m` confirm individual chat-bubble images, an individual chat background, and top/bottom bar transparency settings. They do not establish a global ZIP theme importer, six-page background loader, global icon alias map, or particle engine. The proposed package format in this repository is a community convention under development, not a verified current app feature.

## Layout

```text
ZaloThemes/
├── README.md
├── docs/DIY_GUIDE.md
├── docs/translations/{en,vi}/
├── spec/                 # authoritative map when available
├── templates/christmas/
├── templates/spring_2027/
├── dist/                 # validated release ZIPs
├── previews/
└── tools/{validate_theme.py,pack_theme.py}
```

## Theme packs

No original Christmas or Spring 2027 theme assets have been supplied yet. Their folders are reserved; no fabricated ZIPs are advertised as downloads.

| Theme | Preview | Download |
|---|---|---|
| Christmas | Awaiting original assets | Pending |
| Spring 2027 | Awaiting original assets | Pending |

## Current supported workflow

The currently checked public ZolaCN source exposes individual imports for My Bubble, Other Bubble, and Chat Background, plus top/bottom transparency settings. Use those controls for current builds. The global ZIP workflow is future-facing and requires a compatible importer in the app.

See the [DIY Guide](docs/DIY_GUIDE.md) for the status distinction, asset guidance, proposed draft format, and AI-assisted authoring prompt.

## Validate and package

```bash
python tools/validate_theme.py path/to/theme-folder
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
```

The tools check archive hygiene, JSON syntax, PNG readability, and optional asset coverage. A clean validation result does not prove runtime compatibility with the app.

## Contributing

PRs are welcome. Submit original/redistributable artwork, a preview, author credit, version tested, and import notes. Keep ZIP roots flat and exclude `__MACOSX`, `.DS_Store`, absolute paths, and parent traversal paths.

Artwork retains its author's license. Documentation and tooling are MIT unless otherwise stated. Do not redistribute third-party characters, game assets, logos, or promotional art without permission.

## Languages

- [简体中文 DIY 指南](docs/DIY_GUIDE.md)
- [English quick guide](docs/translations/en/README.md)
- [Tiếng Việt](docs/translations/vi/README.md)
