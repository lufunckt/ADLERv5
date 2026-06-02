$env:NODE_OPTIONS = "" # placeholder to allow env overrides if needed

Set-Location $PSScriptRoot

npm install

npm run dev -- --host 0.0.0.0 --port 5173
