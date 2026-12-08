import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
manifest_path = ROOT / "aod/content/manifest.xml"
metadata_path = ROOT / "aod/aod_description.xml"

tree = ET.parse(manifest_path)
root = tree.getroot()
assert root.tag == "Aod", f"Unexpected root element: {root.tag}"

dial = root.find("./Layer[@name='rotatingDial']")
assert dial is not None, "Missing rotatingDial group"
assert dial.get("rotation") == "#minute*6+#second*0.1", "Dial must use absolute live time"
assert dial.get("pivotX") == "-82" and dial.get("pivotY") == "1200", "Unexpected dial pivot"
assert dial.get("rotation") == "#minute*6+#second*0.1"
assert root.get("useVariableUpdater") == "Battery,DateTime.Second", "Second-level time updater missing"

lines = dial.findall("Line")
assert len(lines) == 90, f"Expected 90 mechanical ticks, found {len(lines)}"
assert len(dial.findall("Text")) == 12, "Expected twelve five-minute labels"

# The digital time and capsule must remain outside the rotating group.
outside_names = [node.get("name") for node in root.findall("DateTime")]
assert len(outside_names) == 2, "Expected separate hour and minute DateTime elements"
assert root.find("./Rectangle[@strokeColor='#FFE2E2E2']") is not None, "Missing outlined minute capsule"
assert dial.get("hardware") == "false", "Dial layer should avoid an unnecessary hardware buffer"

# Keep the artwork monochrome: the former gold palette must not return.
serialized = manifest_path.read_text(encoding="utf-8").lower()
assert "#c6a15b" not in serialized and "#ffc6a15b" not in serialized, "Gold accent found"
assert "strtouppercase(formatdate('dd mmm yyyy'" in serialized, "Date must be uppercase and live"
assert "strtouppercase(formatdate('eeee'" in serialized, "Weekday must be uppercase and live"
assert "battery_enable" in serialized and "#battery_level" in serialized, "Battery binding missing"

metadata = ET.parse(metadata_path).getroot()
assert metadata.findtext("theme_type") == "maml_style"
assert metadata.findtext("support_battery") == "1"

print("AOD source validation passed: XML is well-formed; dial, time, date, monochrome palette, and battery bindings are present.")
