# RG10 machine-side steps (Windows PowerShell), kit v1, 24 Oct 2026

Run these in order on your Docker machine. Nothing here calls a model or spends credits.
Send me the outputs marked **SEND** (copy the text, never a key). Stop at the first unexpected result.

The kit holds a copy of the locked E-7 tree (`locked/`), the generation tool v1.1.0 (`tool/`) and the
S-12 commit as a git bundle (`tdea/`). `SHA256SUMS.txt` lists every file's hash. The originals in the
project files stay unchanged.

## 0. Unpack and check the kit

```powershell
New-Item -ItemType Directory C:\RG10 -Force | Out-Null
Expand-Archive .\rg10_machine_kit_v1.zip -DestinationPath C:\RG10
cd C:\RG10\rg10_machine_kit_v1
$bad = Get-Content SHA256SUMS.txt | ForEach-Object {
  $h, $p = $_ -split '  ', 2
  if ((Get-FileHash $p -Algorithm SHA256).Hash.ToLower() -ne $h) { $p } }
"files that differ: $($bad.Count)"          # must be 0
$Img = "sha256:166dc71f404e3ef46bfc73ec57814d8580070272c6a5fb71ae2089c7733523d3"
```

## 1. Verify and save the pinned sandbox image (row 5)

Do not run `docker build`: a rebuild gives a different image.

```powershell
$id = docker image inspect tdea-rg10-sandbox --format "{{.Id}}"
if ($id -ne $Img) { throw "tdea-rg10-sandbox is $id, not the pinned image" }
docker save tdea-rg10-sandbox -o C:\RG10\tdea-rg10-sandbox_166dc71f.tar
(Get-FileHash C:\RG10\tdea-rg10-sandbox_166dc71f.tar -Algorithm SHA256).Hash     # SEND
tar -tf C:\RG10\tdea-rg10-sandbox_166dc71f.tar | Select-String $Img.Substring(7)  # SEND; expect one blobs/sha256/166dc71f... line
```

If the last command prints nothing, SEND `tar -xOf C:\RG10\tdea-rg10-sandbox_166dc71f.tar index.json`
instead. Keep the tar offline; it is the pinned image.

## 2. Re-run the Docker smoke test on the S-12 commit (row 7)

This adds the S-12 commit to your local clone as its own branch. Nothing is pushed.

```powershell
cd C:\Users\Lenovo\Desktop\TDEA
git status --porcelain --untracked-files=no      # must print nothing
git fetch C:\RG10\rg10_machine_kit_v1\tdea\rg10-s12-keys.bundle rg10-s12-keys:rg10-s12-keys
git switch rg10-s12-keys
git rev-parse HEAD                               # must be 0172703be3a144a125e6cbc3e0d89fa2db089728
if (-not (Test-Path .venv-smoke)) { py -3.11 -m venv .venv-smoke }
.venv-smoke\Scripts\python -m pip install -e .
$env:PYTHONPATH = "harness"
.venv-smoke\Scripts\python -m rg10_harness smoke --image $Img --workdir $env:TEMP\rg10-smoke-s12
docker version --format "{{.Client.Version}} / {{.Server.Version}}"   # SEND
Remove-Item Env:PYTHONPATH
git switch main
```

Expected: `All checks passed; report: ...\smoke-report.json`. **SEND** the last lines of the output and
the file `$env:TEMP\rg10-smoke-s12\smoke-report.json` (upload it to the thread).

## 3. Get and hash the 7B weights (row 6)

The protocol names Qwen2.5-Coder-7B-Instruct as the candidate and requires the quantisation to be
recorded. Use the file you confirm on the decision card (Q4_K_M is shown here).

```powershell
py -3.11 -m pip install -U huggingface_hub
hf download Qwen/Qwen2.5-Coder-7B-Instruct-GGUF --include "*q4_k_m*.gguf" --local-dir C:\RG10\qwen7b
cd C:\RG10\qwen7b
Get-ChildItem -File -Filter *.gguf | Sort-Object Name | ForEach-Object {
  "{0}  {1}" -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name } |
  Set-Content -Encoding ascii C:\RG10\weights_manifest.txt
Get-Content C:\RG10\weights_manifest.txt                                     # SEND
(Get-FileHash C:\RG10\weights_manifest.txt -Algorithm SHA256).Hash.ToLower()  # SEND: this is the --model-version hash
```

For serving, download a Windows build of llama.cpp from its GitHub releases page and record its
version with `llama-server --version` (**SEND**). Do not start the server yet.

## 4. API key (row 6)

Only in the shell that will run the tool. Never paste it into chat, a file or a script.

```powershell
# PowerShell 7
$env:ANTHROPIC_API_KEY = Read-Host "Anthropic API key" -MaskInput
# Windows PowerShell 5.1 instead
$s = Read-Host "Anthropic API key" -AsSecureString
$env:ANTHROPIC_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)); Remove-Variable s
# check it is set without showing it
"key set: $([bool]$env:ANTHROPIC_API_KEY)"
```

Remove it after use with `Remove-Item Env:ANTHROPIC_API_KEY`. Do not use `setx`.
The `plan` step below does not need the key.

## 5. Price check and the no-cost plan (row 8)

> **CORRECTION, 24 Oct 2026: do not use step 5 as written.** On Windows, `build_prompts.py` writes the
> prompt files with CRLF line endings. Their bytes then fail the tool's hash check. The manifest is written
> with LF, so it still matches. As a result `plan` correctly refuses all 96 prompts. Leave `C:\RG10\work`
> as it is and do not use those prompts. A replacement step 5 will ship with machine kit v2. That kit will
> contain prebuilt LF prompts, verified against the lock, after the E-7 v2 decision.

Open the official pricing page (https://platform.claude.com/docs/en/about-claude/pricing) and note the
Claude Haiku 4.5 input and output price per million tokens, with the date and time. Then build the
prompts on a working copy of the locked tree and run `plan`, which makes no network call:

```powershell
Copy-Item -Recurse C:\RG10\rg10_machine_kit_v1\locked\evidence_gate C:\RG10\work
cd C:\RG10\work
py -3.11 rg10\engine\build_prompts.py            # expect "prompt checks: PASS"
cd C:\RG10
py -3.11 C:\RG10\rg10_machine_kit_v1\tool\rg10_generate.py plan --materials C:\RG10\work --lock C:\RG10\rg10_machine_kit_v1\locked\LOCK_E7.json --provider anthropic --model claude-haiku-4-5-20251001 --family haiku --price-in <input price> --price-out <output price>
```

**SEND** the prices with where and when you checked them, and the `plan` output. Its worst case must
be under USD 30. If `plan` reports a lock or prompt mismatch, stop and send the message.

Do not run `rg10_generate.py run` until you have given the generation go.
