#!/usr/bin/env python3
"""Build an experimental MIUI AOD .mtz package from the repository source.

This creates the conventional nested structure:
  .mtz ZIP
    description.xml
    aod  (inner ZIP, deliberately without an extension)
      aod_description.xml
      content/manifest.xml

A successful build proves archive structure only, not Xiaomi parser compatibility.
"""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
AOD_DIR = ROOT / "aod"
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
OUTPUT = DIST / "Sol-Mechanical-Edition-TEST.mtz"

# Validate source XML before packaging.
manifest = AOD_DIR / "content" / "manifest.xml"
metadata = AOD_DIR / "aod_description.xml"
ET.parse(manifest)
ET.parse(metadata)

description = """<?xml version="1.0" encoding="utf-8" standalone="yes"?>
<MIUI-Theme>
    <title>Sol - Mechanical Edition</title>
    <designer>Zibah04</designer>
    <author>Zibah04</author>
    <version>0.1.0-test</version>
    <uiVersion>12</uiVersion>
    <keywords>AOD,Clock,Minimalist,Mechanical</keywords>
</MIUI-Theme>
"""

# Build the nested AOD component archive in memory.
import io
aod_buffer = io.BytesIO()
with ZipFile(aod_buffer, "w", ZIP_DEFLATED) as aod_zip:
    aod_zip.write(metadata, "aod_description.xml")
    aod_zip.write(manifest, "content/manifest.xml")

# Build the outer MTZ archive; AOD module is a nested ZIP named "aod".
with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as mtz:
    mtz.writestr("description.xml", description)
    mtz.writestr("aod", aod_buffer.getvalue())

# Re-open and verify both archive layers and the required files.
with ZipFile(OUTPUT, "r") as mtz:
    assert set(mtz.namelist()) == {"description.xml", "aod"}
    inner_bytes = mtz.read("aod")
    with ZipFile(io.BytesIO(inner_bytes), "r") as aod_zip:
        assert set(aod_zip.namelist()) == {
            "aod_description.xml",
            "content/manifest.xml",
        }
        ET.fromstring(aod_zip.read("aod_description.xml"))
        ET.fromstring(aod_zip.read("content/manifest.xml"))

print(f"Built experimental package: {OUTPUT}")
print(f"Package size: {OUTPUT.stat().st_size:,} bytes")
