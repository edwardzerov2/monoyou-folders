import configparser
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import unittest
import xml.etree.ElementTree as ET

import build

class FolderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root=Path(cls.temp.name)
        cls.out=cls.root/"generated"
        for mode in build.MODES:
            for color in build.COLORS:
                build.build_variant(cls.out,mode,color)

    def test_all_svg_geometry_colors_and_aliases(self):
        source_paths=sorted(build.SOURCE.rglob("*"))
        relatives={p.relative_to(build.SOURCE) for p in source_paths}
        for mode in build.MODES:
            for color in build.COLORS:
                theme=self.out/mode/build.name(mode,color)
                self.assertEqual({p.relative_to(theme) for p in theme.rglob("*")},relatives)
                palette=json.loads((build.ROOT/"palettes"/mode/f"{color}.json").read_text())
                for p in source_paths:
                    dst=theme/p.relative_to(build.SOURCE)
                    if p.is_symlink():
                        self.assertTrue(dst.is_symlink())
                        self.assertEqual(os.readlink(p),os.readlink(dst))
                        self.assertTrue(dst.exists())
                    elif p.is_file() and p.suffix==".svg":
                        original=p.read_text()
                        original_colors={x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", original)}
                        mapping=({"#929292":"step2","#2C2C2C":"step6","#C6C6C6":"overlay0","#1B1B1B":"text"}
                                 if mode=="helius" and original_colors!={"#929292"} else
                                 {"#929292":"subtext","#2C2C2C":"overlay2","#C6C6C6":"text","#1B1B1B":"overlay0"})
                        expected=re.sub(r"#[0-9a-fA-F]{6}\b",lambda m:palette[mapping[m.group().upper()]],original)
                        self.assertEqual(dst.read_text(),expected)
                        ET.fromstring(expected)
                    elif p.is_file() and p.name in ("AUTHORS","LICENSE"):
                        self.assertEqual(p.read_bytes(),dst.read_bytes())
                index=configparser.ConfigParser()
                index.read(theme/"index.theme")
                self.assertEqual(index["Icon Theme"]["Name"],theme.name)
                self.assertEqual(index["Icon Theme"]["Inherits"],"Papirus-Light" if mode=="helius" else "Papirus-Dark")
                self.assertEqual(len(index["Icon Theme"]["Directories"].split(",")),8)
                self.assertEqual(len(index["Icon Theme"]["ScaledDirectories"].split(",")),6)

    def test_pairs_and_reproducibility(self):
        for color in build.COLORS:
            a=self.root/f"{color}.tar.gz"
            b=self.root/f"{color}-2.tar.gz"
            build.archive_family(a,self.out,color)
            build.archive_family(b,self.out,color)
            self.assertEqual(a.read_bytes(),b.read_bytes())
            with tarfile.open(a) as tar:
                self.assertEqual({m.name.split("/")[0] for m in tar.getmembers()},
                                 {build.name(mode,color) for mode in build.MODES})
                for m in tar.getmembers():
                    if m.issym():
                        self.assertEqual(Path(m.linkname).name,m.linkname)

    def test_isolated_pair_install_uninstall(self):
        env={**os.environ,"XDG_DATA_HOME":str(self.root/"xdg")}
        subprocess.run(["bash",str(build.ROOT/"setup.sh"),"-c","cobalt"],env=env,check=True)
        target=self.root/"xdg/icons"
        expected={build.name(mode,"cobalt") for mode in build.MODES}
        self.assertEqual({p.name for p in target.iterdir()},expected)
        for name in expected:
            icon=target/name/"64x64/places/folder.svg"
            self.assertTrue(icon.exists())
            self.assertTrue((target/name/build.MARKER).is_file())
        subprocess.run(["bash",str(build.ROOT/"setup.sh"),"uninstall","-c","cobalt"],env=env,check=True)
        self.assertFalse(list(target.iterdir()))

if __name__=="__main__":
    unittest.main()
