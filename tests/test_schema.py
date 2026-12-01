import json
from pathlib import Path

SCHEMA = Path(__file__).parent.parent / "schema" / "migration-record.schema.json"


def test_schema_is_valid_json():
    schema = json.loads(SCHEMA.read_text())
    assert schema["title"] == "OpenMigrations migration record"
    assert "breaking_changes" in schema["required"]
