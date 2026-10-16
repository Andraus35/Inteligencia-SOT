#!/usr/bin/env bash
# Publicação técnica autorizada no host; nunca dentro do job de tradução.
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
project_dir=$(cd -- "$script_dir/../../.." && pwd)
cd -- "$project_dir"
exec python3 -B scripts/publication_guard.py publish
