# MonoYou Folders

Monochromatic folder icon themes for Helius and Luna. See the [MonoYou website](https://edwardzerov2.github.io/monoyou-colors/) for palettes and the ecosystem.

## Requirements

Install [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Helius inherits remaining icons from Papirus-Light; Luna inherits them from Papirus-Dark.

## Installation

### Automatic

Requires Bash, curl and Python 3.12+.

```bash
curl -fsSL https://raw.githubusercontent.com/edwardzerov2/monoyou-folders/main/install.sh | bash
```

Install only a color pair by replacing `bash` with `bash -s -- -c cobalt`. Add `-t helius` or `-t luna` to select one mode. The installer verifies the release checksums before installation. To remove a managed pair, run `bash install.sh uninstall -c cobalt` from a local checkout.

### Manual

#### From release

Download your preferred color pair from the [latest release](https://github.com/edwardzerov2/monoyou-folders/releases/latest). Verify downloaded archives with `sha256sum --ignore-missing -c SHA256SUMS` (download `SHA256SUMS` alongside them).

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/icons"
tar -xzf monoyou-folders-cobalt.tar.gz -C "${XDG_DATA_HOME:-$HOME/.local/share}/icons"
```

Select your preferred icon theme in desktop settings. Manual extraction and managed installation are separate; do not extract over themes installed by the installer.

#### From source

Requires Git, Bash and Python 3.

```bash
git clone https://github.com/edwardzerov2/monoyou-folders.git
cd monoyou-folders
bash setup.sh -c cobalt
```

Omit `-c` to install all families. Use `-t helius` or `-t luna` to limit installation to one mode.

## Credits & License

Based on [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Original SVGs recolored in November 2026 and migrated to Helius and Luna in December 2026. Licensed under the [GNU GPL v3](LICENSE).
