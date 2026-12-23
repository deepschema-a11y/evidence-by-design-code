# upload.sh
#!/usr/bin/env bash
set -euo pipefail
dir="$1"; release="$2"
bucket="s3://tessera-evidence"
if aws s3 ls "$bucket/$release/manifest.json" >/dev/null 2>&1; then
  echo "release $release already stored; refusing to overwrite" >&2
  exit 1
fi
aws s3 cp --recursive "$dir" "$bucket/$release/"
