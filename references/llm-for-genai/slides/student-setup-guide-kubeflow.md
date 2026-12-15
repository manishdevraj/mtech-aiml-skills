---
subject: llm-for-genai
source_type: slides
original_file: "raw_sources/llm-for-genai/electives/Remote Lab Access and Setup/Student_setup_guide_kubeflow.pdf"
sha256: 00380b90d965909b58925e87085fd8e82dc6e86758936df6ea901e818b485d42
page_count: 11
---

# Student_setup_guide_kubeflow

## [Slide 1]

LLM Experiments on Kubeflow 
Student Setup Guide 
Lab Access: https://prayogshala.bits-pilani.ac.in/auth/login 
Sign in to BITS Prayogshala using your BITS credentials. 
Click on Launch Lab 
Book a slot

## [Slide 2]

Booking Confirmation 
 
 
 
Click on Start Session

## [Slide 3]

This will open the dex sign in page. Again sign in using BITS ID. 
 
 
 
 
Opens to the dashboard.

## [Slide 4]

KUBEFLOW SETUP FOR LLM 
 
This guide gets your Kubeflow notebook ready for the LLM/NLP experiments in this course 
(LoRA, QLoRA, fine-tuning, RAG, embeddings, evaluation). The course environment is installed 
into a Python virtual environment (venv) that lives on your 15 GB NFS data volume, so it 
persists across pod restarts. 
Important path convention 
Do not use the “~” character (it points to the pod home directory, which is reset when the pod 
restarts). Always work inside your data-volume directory and use relative paths beginning with 
“./” so your files and environment stay on the persistent NFS volume. 
1. Before you start — create the notebook server 
Follow the default lab manual steps, customised as below: 
1. Create a data volume of 15 GB on NFS-client. This becomes your working directory and 
persists across pod restarts. 
 
2. Create a new notebook server and select JupyterLab. 
 
3. Image: the CUDA-enabled PyTorch image from the lab registry: 
10.152.183.210:5000/bits-sudo-jupyter-pytorch-cuda-full 
4. Select a workspace volume of 6 GB (scratch/home for the pod). 
5. Under Advanced options → Toleration group, select a GPU node: L40S or A100. 
Where things live 
• 
15 GB NFS data volume = your working directory. Put your venv, the two setup scripts, 
and your notebooks here. This survives pod restarts. A venv with the LLM libraries is a 
few GB, so keep an eye on the 15 GB limit. 
• 
6 GB workspace volume = pod scratch/home. Do not rely on it for anything you want to 
keep. 
You can reuse the same 15 GB data volume across different notebook servers, and create 
many Jupyter notebooks inside one server. If you run low on the 15 GB: download finished 
notebooks to your local machine, delete them (and any large outputs) from the data volume, 
then start new experiments.

## [Slide 5]

For labkit.py to auto-detect Kubeflow, name your data volume data so it mounts at 
/home/jovyan/data. If you used a different name, labkit still works but you may need to pass the 
path manually. 
2. What you will end up with 
A single Python venv on your data volume that supports the course notebooks, including: 
• 
LoRA and QLoRA fine-tuning (transformers, peft, bitsandbytes, accelerate) 
• 
SFT / DPO with trl 
• 
Tokenization, datasets, evaluation (tokenizers, datasets, evaluate) 
• 
Embeddings and retrieval / RAG (sentence-transformers, faiss-cpu) 
• 
Plotting and classical ML (matplotlib, seaborn, scikit-learn, pandas) 
• 
Experiment tracking (wandb) and notebook widgets (ipywidgets) 
Two scripts drive everything. Keep both in your data-volume working directory (next to the venv, 
not inside it): 
File 
Purpose 
./setup_env.sh 
Creates the venv, installs the baseline, and registers the Jupyter 
kernel. Run from your data-volume directory. 
./check_env.py 
Verifies the install. Run with ./venv/bin/python ./check_env.py 
labkit.py 
Standard notebook bootstrap (the first cell of every course 
notebook 
3. Make sure Python 3.11 is available 
The venv is built on Python 3.11. Check whether it is installed: 
python3.11 --version 
# expected: Python 3.11.x 
If it is missing on your image, install it (Ubuntu): 
sudo apt update 
sudo apt install python3.11 python3.11-venv -y 
If python3.11 is not available, setup_env.sh will fall back to the image’s default python3, which is 
fine for this course. 
 
4. Put the two scripts in your data-volume directory 
Open a terminal in JupyterLab (File → New → Terminal), then change into your 15 GB data-
volume directory (the one shown in the JupyterLab file browser). Everything below assumes you 
are in that directory. 
cd <your data-volume directory> 
pwd   # confirm you are on the data volume, not the pod home 
Place setup_env.sh, check_env.py, and labkit.py here. Either: 
• 
Upload them via the JupyterLab file browser into this directory, or

## [Slide 6]

• 
Create them with a text editor: nano ./setup_env.sh (paste, save), then nano 
./check_env.py 
Make the install script executable (optional but tidy): 
chmod +x ./setup_env.sh 
5. Run the setup — 3 steps 
Step 1 — Build the venv and install the baseline 
From your data-volume directory: 
bash ./setup_env.sh 
This takes about 2–4 minutes on the first run. It will: 
• 
Create ./venv using --system-site-packages, so it inherits the image’s working torch + 
CUDA instead of re-downloading large GPU wheels. 
• 
Install all course-baseline packages into ./venv with pinned versions. 
• 
Register the venv as a Jupyter kernel named “Python (LLM venv)”. 
• 
Save exact versions to ./llm_baseline_requirements.txt. 
Step 2 — Select the venv kernel in your notebook 
Activating a venv in the terminal does NOT change which Python your notebook uses. You must 
switch the notebook to the venv kernel: 
In the notebook menu: Kernel → Change Kernel → “Python (LLM venv)”. 
If you had the notebook open before running setup, refresh the kernel list (reopen the notebook 
or use Kernel → Change Kernel) so the new kernel appears. 
Step 3 — Verify the environment 
From the terminal, run the checker with the venv’s interpreter: 
./venv/bin/python ./check_env.py 
You should see a summary ending with “All checks passed”. If anything fails, see 
Troubleshooting (Section 9). 
6. labkit.py — the notebook bootstrap 
What labkit.py is: A small portable library that every course notebook imports first. It detects 
whether you are on Colab or Kubeflow, points the HuggingFace cache at the right persistent 
location, finds your GPU, and provides a standard API for loading models, managing disk, and 
saving training outputs. Using it means you do not have to adjust paths or device settings when 
moving between environments. 
6.1 Place labkit.py in your data-volume directory 
labkit.py must be in the same directory as your notebooks — your 15 GB NFS data-volume 
directory. Upload or create it there: 
# In JupyterLab terminal, from your data-volume directory: 
ls labkit.py    # should show the file

## [Slide 7]

labkit.py auto-detects Kubeflow by checking whether /home/jovyan/data exists. If your data 
volume is named data it mounts there automatically. If you used a different volume name (e.g. 
llmall), labkit still runs but it may fall back to the current working directory for caching — place 
labkit.py in that working directory. 
On Colab 
1. Runtime → Change runtime type → GPU (when required). 
2. Put `labkit.py` and the three other files in your Google Drive "Colab Notebooks" folder. 
3. Run the first cell and approve the Drive-access popup. 
4. The models download fresh each session to the ephemeral `/content` disk — no Drive 
space used. 
5. Token: add it under Secrets (key icon) with the name `HF_TOKEN` and notebook access on. 
 
6.2 Standard first cell — identical in every notebook 
Every course notebook starts with these two lines. They must come before any import of 
transformers, datasets, or trl, because labkit.setup() sets HF_HOME, which HuggingFace reads 
only at import time. 
import labkit 
L = labkit.setup()          # MUST be before importing transformers / datasets / 
trl 
 
setup() prints a summary and returns L, a namespace with these attributes: 
 
Attribute 
Value / description 
L.ENV 
"colab" | "kubeflow" | "local" 
L.DEVICE 
"cuda" | "cpu" | "mps" 
L.DTYPE 
"bfloat16" | "float16" | "float32" 
L.IS_GPU 
True if a CUDA GPU is available 
L.GPU_MEM_GB 
GPU memory in GiB (0.0 if no GPU) 
L.CACHE_ROOT 
Path to the HF model/dataset cache (on the data volume) 
L.WORK_DIR 
Path to the lab-work output directory (on the data volume) 
L.PERSIST_ROOT 
Root of the persistent volume (/home/jovyan/data on 
Kubeflow) 
 
 
Complete example — standard notebook opening 
This is the opening you will see (and should not modify) at the top of every course notebook: 
# ── Cell 1: environment bootstrap (run this first, always) ────────────── 
import labkit

## [Slide 8]

L = labkit.setup()          # sets HF_HOME — must precede all HF imports 
 
labkit.ensure({             # install only if missing; never upgrades 
    "trl": "trl==0.12.1", 
}) 
 
# ── Cell 2: imports (after setup) ─────────────────────────────────────── 
import torch 
from transformers import AutoModelForCausalLM, AutoTokenizer 
from peft import LoraConfig, get_peft_model 
 
# ── Cell 3: load model from cache ─────────────────────────────────────── 
MODEL = "Qwen/Qwen2.5-0.5B-Instruct" 
tokenizer, model = labkit.load_model(MODEL) 
 
print(f"Device: {L.DEVICE}  |  dtype: {L.DTYPE}  |  GPU mem: {L.GPU_MEM_GB} GiB") 
 
7. What is in the environment 
The exact pinned versions are: 
Package 
Version 
torch (inherited from image) 
2.5.1 (+cu124) 
transformers 
4.46.3 
tokenizers 
0.20.3 
datasets 
3.1.0 
accelerate 
1.1.1 
peft 
0.13.2 
trl 
0.12.1 
bitsandbytes 
0.44.1 
safetensors 
0.4.5 
huggingface_hub 
0.26.2 
sentencepiece 
0.2.0 
protobuf 
4.25.5 
evaluate 
0.4.3 
sentence-transformers 
3.3.1 
faiss-cpu 
1.9.0 
scikit-learn 
1.5.2 
pandas 
2.2.3 
numpy 
>=2.0, <3

## [Slide 9]

Package 
Version 
matplotlib 
3.9.2 
seaborn 
0.13.2 
tqdm 
4.67.0 
ipywidgets 
8.1.5 
wandb 
0.18.7 
These versions are known to work together. torch is intentionally not reinstalled — the venv 
reuses the tested torch + CUDA from the image. Do not upgrade individual packages unless 
you know what you are doing: transformers, peft, accelerate, and bitsandbytes are version-
coupled, and breaking one can break the others. numpy is kept at 2.x to match the image’s 
scipy build. 
8. After a pod restart 
Because the venv lives on the 15 GB NFS data volume, your installed packages persist across 
pod restarts. You do not normally need to reinstall. 
Typical restart workflow: 
1. Open a terminal and cd into your data-volume directory. 
2. In the notebook: Kernel → Change Kernel → “Python (LLM venv)”. 
If the “Python (LLM venv)” kernel is missing from the menu after a restart (the kernel registration 
can live on the ephemeral home volume), just re-run the setup script. It detects the existing 
venv, skips reinstalling, and re-registers the kernel in a few seconds: 
cd <your data-volume directory> 
bash ./setup_env.sh 
9. File paths in notebooks — important 
Many tutorials and Colab notebooks save outputs to /content/... — that path does NOT exist in 
Kubeflow. With labkit.py, paths are always correct on both platforms: 
# RECOMMENDED: use labkit (platform-independent) 
out_dir = labkit.training_dir("lora_experiments") 
# → /home/jovyan/data/lab-work/lora_experiments  (Kubeflow) 
# → /content/lab-work/lora_experiments            (Colab) 
 
# ALSO OK: manual relative path (Kubeflow only) 
import os 
WORK_DIR = os.path.abspath("./lora_experiments")  # relative to data volume 
os.makedirs(WORK_DIR, exist_ok=True) 
As long as the notebook itself is opened from your data-volume directory, “./” resolves onto the 
persistent NFS volume and your outputs survive pod restarts. Avoid “~/”, which points at the 
ephemeral pod home. 
10. Troubleshooting

## [Slide 10]

Symptom 
Fix 
Notebook can’t import transformers 
/ peft / etc., even after setup 
You did not select the venv kernel. Kernel → Change Kernel → 
“Python (LLM venv)”. 
“Python (LLM venv)” kernel not in 
the menu 
Re-run bash ./setup_env.sh from your data-volume directory; it 
re-registers the kernel. 
ImportError: cannot import name X 
from transformers 
A different (system) Python is active. Confirm the venv kernel is 
selected, or run ./venv/bin/python ./check_env.py. 
CUDA Setup failed despite GPU 
being available 
bitsandbytes / CUDA mismatch. Re-run bash ./setup_env.sh. 
Confirm nvidia-smi works and torch.cuda.is_available() is True. 
No module named 'bitsandbytes' 
Install incomplete. Re-run bash ./setup_env.sh, then re-select 
the kernel. 
RuntimeError: No GPU found 
Your pod has no GPU. Recreate the server selecting an L40S or 
A100 toleration group. 
FileNotFoundError: /content/... 
A notebook still uses Colab paths. Use ./ relative paths under 
your data volume (Section 8). 
import labkit fails with 
ModuleNotFoundError 
labkit.py is not in your working directory (or the directory the 
notebook was opened from). Place labkit.py in your data-volume 
directory and reopen the notebook from there. 
labkit.setup() shows env=local 
instead of env=kubeflow 
Your data volume is not named 'data', so /home/jovyan/data 
does not exist. This is usually harmless — labkit falls back to 
cwd. Rename the volume to 'data' on your next notebook server 
if you want auto-detection. 
disk_report() shows very large 
filesystem free (thousands of GB) 
This is correct — it shows the whole NFS share. Your 15 GB 
quota is reflected in the HF cache + lab work + venv lines above 
it. 
Out of space on the data volume 
Download finished notebooks locally, delete large outputs/old 
adapters, or recreate the venv. 
11. Summary cheat sheet 
Situation 
Command (run from your data-volume directory) 
First-time setup 
bash ./setup_env.sh, then Kernel → Change Kernel → Python 
(LLM venv) 
After a pod restart 
Re-select the venv kernel; re-run bash ./setup_env.sh only if the 
kernel is missing 
Verify the environment 
./venv/bin/python ./check_env.py 
Notebook output path says 
/content/... 
Use ./ relative paths under the data volume (Section 8) 
 
If you get stuck, share the full error message (not just the last line) when asking for help. 
Lab support email id : csislabsupport@wilp.bits-pilani.ac.in

## [Slide 11]

With your BITS ID, error message/screenshot of the error.
