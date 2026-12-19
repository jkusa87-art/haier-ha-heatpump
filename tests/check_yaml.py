"""Static checks, not a simulator or approval for live operation."""
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
class ConfigLoader(yaml.SafeLoader):
    pass
ConfigLoader.add_constructor("!secret", lambda loader, node: ("secret", loader.construct_scalar(node)))
ConfigLoader.add_constructor("!include", lambda loader, node: ("include", loader.construct_scalar(node)))
for path in sorted(root.rglob("*.yaml")):
    with path.open(encoding="utf-8-sig") as file:
        data = yaml.load(file, Loader=ConfigLoader)
    if path.name == "haier-pompa.yaml":
        assert data["substitutions"]["allow_register_writes"] == "false"
        assert data["ota"][0]["password"] == ("secret", "ota_password")
        code = data["esphome"]["on_loop"]["then"][0]["lambda"]
        assert code.index("if (!${allow_register_writes})") < code.index("write_array(")
    print(path.relative_to(root))
