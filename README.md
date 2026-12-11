# Report generator

Synthetic report assembly demonstration. Reads JSON summaries from the demonstration pipelines and produces a self-contained HTML report with pipeline provenance.

**Demonstration only:** synthetic data and illustrative code; not validated for clinical, diagnostic, research or production use. No patient data or proprietary code is included.

## Run

```bash
python src/report.py --input sample_data/pipeline-result.json --output output/report.html
```

## Docker

```bash
docker build -t report-generator .
docker run --rm -v "$PWD/sample_data:/data" -v "$PWD/output:/output" report-generator --input /data/pipeline-result.json --output /output/report.html
```

Container: `ghcr.io/bioinformatics-hub-1/report-generator:latest`. CI tests the code and publishes on pushes to main. See VERSION and CHANGELOG.md.
