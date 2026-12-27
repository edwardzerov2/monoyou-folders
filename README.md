# MonoYou Folders

Monochromatic folder icon themes for Helius and Luna. See the [MonoYou website](https://edwardzerov2.github.io/monoyou-colors/) for palettes and the ecosystem.

## Requirements

Install [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Helius inherits remaining icons from Papirus-Light; Luna inherits them from Papirus-Dark.

## Installation

### From release

Install with curl and Python 3.12+:

```bash
curl -fsSL https://raw.githubusercontent.com/edwardzerov2/monoyou-folders/main/install.sh | bash -s -- -c cobalt
```

Omit `-c` to install all colors, or use `-t helius` / `-t luna` to install a single mode. From a local checkout, use `bash install.sh uninstall -c cobalt` to remove a managed pair. The installer resolves the latest stable release, verifies the SHA-256 checksums, and stages all selected packages before installing.

For manual installation, download a color pair from the [latest release](https://github.com/edwardzerov2/monoyou-folders/releases/latest). Each archive includes both Helius and Luna.

Extract the two theme directories into your user icon directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/icons"
tar -xzf monoyou-folders-cobalt.tar.gz -C "${XDG_DATA_HOME:-$HOME/.local/share}/icons"
```

Select your preferred icon theme in your desktop settings. To verify the archive, download `SHA256SUMS` alongside it and run `sha256sum --ignore-missing -c SHA256SUMS`.

Manual extraction and managed installation are separate. Do not extract over a theme installed by either managed installer; remove manually installed directories before switching to managed installation.

### From source

Requires Git and Python 3.

```bash
git clone https://github.com/edwardzerov2/monoyou-folders.git
cd monoyou-folders
bash setup.sh -c cobalt
```

Omit the color filter to install all families. Use `-t helius` or `-t luna` to install a single mode.

```bash
bash setup.sh uninstall -c cobalt
```

## Build

```bash
python3 build.py --package dist
```

Add `-c cobalt` to build a single color pair. Use `--directory dist` instead to generate unpacked themes.

## Credits & License

Based on [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Original SVGs recolored in November 2026 and migrated to Helius and Luna in December 2026. Licensed under the [GNU GPL v3](LICENSE).
