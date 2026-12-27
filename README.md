# MonoYou Folders

Monochromatic folder icons based on Papirus, part of the [MonoYou ecosystem](https://edwardzerov2.github.io/monoyou-colors/#apps).

**Helius** and **Luna** each contain nine color families: Amber, Amethyst, Cobalt, Copper, Crimson, Lagoon, Pine, Rose and Slate.

The original icon geometry is preserved at every size, including the simplified 16px silhouettes and HiDPI variants. The folder front uses `subtext`, the back and tab use `overlay2`, the paper and highlights use `text`, and the pictogram uses `overlay0`.

## Requirements

Install [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Both MonoYou modes inherit remaining icons from Papirus-Dark, as before.

## Installation

### From source

```bash
git clone https://github.com/edwardzerov2/monoyou-folders.git
cd monoyou-folders
bash setup.sh
```

Install both modes of a single family, or just one:

```bash
bash setup.sh -c cobalt
bash setup.sh -t luna -c cobalt
```

Uninstall a theme managed by the installer:

```bash
bash setup.sh uninstall -t luna -c cobalt
```

Themes install under `${XDG_DATA_HOME:-$HOME/.local/share}/icons`. Select your preferred icon theme in your desktop settings. The default installs all 18 themes.

The older Cold, Neutral and Warm themes remain in Git history; existing local installations are not removed automatically.

## Build

Python 3 is the only build dependency.

```bash
python3 build.py --directory dist
python3 build.py --package packages
python3 build.py -c cobalt --package packages
```

The directory build separates Helius and Luna. The packages group both modes by family, for example `monoyou-folders-cobalt.tar.gz`. Each of the nine archives contains two complete themes, ready for manual extraction into your icon directory. Manual extraction and managed installation are separate; do not extract over existing managed themes.

GitHub Actions also builds the archives.

## Credits & License

Based on [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme). Colors from [MonoYou Colors](https://github.com/edwardzerov2/monoyou-colors).

Original Papirus folder SVGs recolored in November 2026 and migrated to Helius and Luna in December 2026. Original author and license notices are retained in the source template and the generated themes.

Licensed under [GNU GPL v3](LICENSE).
