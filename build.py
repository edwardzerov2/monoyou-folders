#!/usr/bin/env python3
"""Build MonoYou folder icon themes from the shared original SVG geometry."""
import argparse
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import tarfile
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "src" / "template"
MODES = ("helius", "luna")
COLORS = ("amber", "amethyst", "cobalt", "copper", "crimson", "lagoon", "pine", "rose", "slate")
MARKER = ".monoyou-folders"


ROLE_MAP = {"#929292": "subtext", "#2C2C2C": "overlay2", "#C6C6C6": "text", "#1B1B1B": "overlay0"}
HELIUS_ROLE_MAP = {"#929292": "step2", "#2C2C2C": "step6", "#C6C6C6": "overlay0", "#1B1B1B": "text"}
HEX = re.compile(r"#[0-9a-fA-F]{6}\b")


def recolor(svg, colors, mode):
    # Keep the layered folder's luminance order in both modes, rather than
    # reversing the appearance. Single-color silhouettes remain dark and
    # readable against the light view background.
    keys = {match.group().upper() for match in HEX.finditer(svg)}
    mapping = HELIUS_ROLE_MAP if mode == "helius" and keys != {"#929292"} else ROLE_MAP
    def replace(match):
        key = match.group().upper()
        if key not in mapping:
            raise ValueError(f"Unknown original SVG color: {key}")
        value = colors[mapping[key]]
        if not re.fullmatch(r"#[0-9a-fA-F]{6}",value):
            raise ValueError(f"Invalid palette color: {value}")
        return value
    return HEX.sub(replace,svg)


def name(mode, color):
    return f"MonoYou-Folders-{mode.title()}-{color.title()}"


def build_variant(output, mode, color):
    colors=json.loads((ROOT/"palettes"/mode/f"{color}.json").read_text())
    theme=output/mode/name(mode,color)
    theme.mkdir(parents=True)
    for source in sorted(SOURCE.rglob("*")):
        dest=theme/source.relative_to(SOURCE)
        if source.is_symlink():
            target=os.readlink(source)
            if Path(target).name != target or not (source.parent/target).exists():
                raise ValueError(f"Unsafe or broken icon alias: {source}")
            dest.symlink_to(target)
        elif source.is_dir():
            dest.mkdir()
        elif source.suffix==".svg":
            dest.write_text(recolor(source.read_text(),colors,mode))
        elif source.name=="index.theme":
            index=source.read_text()
            index=re.sub(r"(?m)^Name=.*$",f"Name={theme.name}",index,count=1)
            fallback="Papirus-Light" if mode=="helius" else "Papirus-Dark"
            index=re.sub(r"(?m)^Inherits=.*$",f"Inherits={fallback}",index,count=1)
            dest.write_text(index)
        elif source.name in ("AUTHORS","LICENSE"):
            shutil.copyfile(source,dest)
        else:
            raise ValueError(f"Unexpected source icon entry: {source}")
    return theme


def archive_family(output, stage, color):
    with output.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for mode in MODES:
                    root=stage/mode/name(mode,color)
                    for path in [root, *sorted(root.rglob("*"))]:
                        info=tar.gettarinfo(str(path),str(Path(root.name)/path.relative_to(root)))
                        info.uid=info.gid=info.mtime=0
                        info.uname=info.gname=""
                        info.mode=0o755 if path.is_dir() else 0o777 if path.is_symlink() else 0o644
                        if path.is_file() and not path.is_symlink():
                            with path.open("rb") as f:
                                tar.addfile(info,f)
                        else:
                            tar.addfile(info)


def icon_dir():
    data = Path(os.environ.get("XDG_DATA_HOME", ""))
    return (data if data.is_absolute() else Path.home()/".local/share")/"icons"


def install(stage, selected, remove=False):
    target = icon_dir()
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError(f"Invalid icon directory: {target}")
    if not target.exists() and remove:
        return
    target.mkdir(parents=True,exist_ok=True)
    for mode,color in selected:
        dest = target/name(mode,color)
        if dest.is_symlink() or (dest.exists() and (not dest.is_dir() or not (dest/MARKER).is_file() or (dest/MARKER).is_symlink())):
            raise ValueError(f"Refusing to replace unmanaged path: {dest}")
    with TemporaryDirectory(prefix=".monoyou-folders-",dir=target) as temp:
        work = Path(temp)
        replacements = []
        for mode,color in selected:
            dest = target/name(mode,color)
            new = work/dest.name
            if not remove:
                shutil.copytree(stage/mode/dest.name,new,symlinks=True)
                (new/MARKER).touch()
            replacements.append((dest,new,work/(dest.name+".backup")))
        applied=[]
        try:
            for dest,new,backup in replacements:
                if dest.exists():
                    dest.rename(backup)
                applied.append((dest,new,backup))
                if not remove:
                    new.rename(dest)
        except BaseException:
            for dest,new,backup in reversed(applied):
                if dest.exists():
                    dest.rename(new)
                if backup.exists():
                    backup.rename(dest)
            raise
    print(target)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("-t","--theme",type=str.lower,choices=(*MODES,"all"),default="all")
    p.add_argument("-c","--color",type=str.lower,choices=(*COLORS,"all"),default="all")
    actions=p.add_mutually_exclusive_group(required=True)
    actions.add_argument("--directory",type=Path,metavar="DIR")
    actions.add_argument("--package",type=Path,metavar="DIR")
    actions.add_argument("--install",action="store_true")
    actions.add_argument("--uninstall",action="store_true")
    a=p.parse_args()
    modes=MODES if a.theme=="all" else (a.theme,)
    colors=COLORS if a.color=="all" else (a.color,)
    selected=[(mode,color) for mode in modes for color in colors]
    if a.uninstall:
        install(None,selected,True)
        return
    if a.package and a.theme!="all":
        p.error("--package requires both Helius and Luna")
    dest=(a.directory or a.package)
    if dest:
        dest=dest.absolute()
        dest.parent.mkdir(parents=True,exist_ok=True)
        if a.directory and (dest.exists() or dest.is_symlink()):
            p.error(f"Output already exists: {dest}")
    with TemporaryDirectory(prefix=".monoyou-build-",dir=dest.parent if dest else None) as temp:
        work=Path(temp)
        stage=work/"themes"
        for mode,color in selected:
            build_variant(stage,mode,color)
        if a.install:
            install(stage,selected)
        elif a.directory:
            stage.rename(dest)
            print(dest)
        else:
            dest.mkdir(parents=True,exist_ok=True)
            for color in colors:
                archive_family(work/f"monoyou-folders-{color}.tar.gz",stage,color)
            for archive in sorted(work.glob("*.tar.gz")):
                archive.replace(dest/archive.name)
            print(dest)


if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError) as exc:
        raise SystemExit(f"Error: {exc}")
