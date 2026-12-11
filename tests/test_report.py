import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from report import render
def test_report(tmp_path):
    src=tmp_path/"in.json"; src.write_text(json.dumps({"pipeline_id":"demo","pipeline_version":"1.2.0","status":"completed","summary":{"n":3}}))
    out=tmp_path/"report.html"; result=render(src,out)
    assert result["status"]=="completed"
    assert "demo" in out.read_text()
