---
source: CS-3 LLM Fine tuning.pptx
course: llm-for-genai
kind: slides
module: unspecified
total_slides: 27
ingested_at: 2026-12-15
---

# CS-3 LLM Fine tuning

<!-- slide:1 -->
## Slide 1: Large Language Models for Generative AI

Dr. Monali Mavani

<!-- slide:2 -->
## Slide 2

Large Language Models for Generative AI
The content for these slides has been obtained from books and various other source on the Internet
I here by acknowledge all the contributors for their material and inputs.
I have provided source information wherever necessary
I have added and modified the content to suit the requirements of the course
Disclaimer and Acknowledgement

<!-- slide:3 -->
## Slide 3: Agenda

Fine-tuning
Instruction fine tuning(IFT)
Parameter Efficient Fine tuning (PEFT)
  - Adapters
  - LoRA and QLoRA
Model Merging

<!-- slide:4 -->
## Slide 4: Fine-tuning

Continued pretraining : Training objective/stage where a pretrained model is further trained on new unlabeled text with the original language-modeling objective e.g. BioBERT
Full Fine-Tuning: update all model weights e.g. Qwen/Qwen2.5-0.5B
PEFT: fine-tunes only a small part of the model, not all weights, to save compute and memory e.g. Llama-family adaptations

<!-- slide:5 -->
## Slide 5: Fine tuning

SFT: train on labeled input-output examples e.g Llama 2-Chat
IFT(Type of SFT): train on instruction-response examples to improve instruction following .e.g Llama 3.1 Instruct
MLM fine-tuning (Type of SFT): adapts BERT-style models to a new domain e.g. DistilBERT

<!-- slide:6 -->
## Slide 6: Few shot learning

GPT 3 showed the world that LLMs could perform tasks beyond what it was trained on.
This ability to learn from the input context, known as in-context learning, can be used to leverage the inherent abilities and knowledge the model gained through pre-training.
Limits of ICL: examples use context on every call and nothing persists in the weights → fine-tuning

<!-- slide:7 -->
## Slide 7: Instruction fine tuning

Observed behavior: Next word prediction
Desired Behavior: Instruction Following

<!-- slide:8 -->
## Slide 8: IFT Data Preparation

Human Authoring
  - Experts or annotators write instruction–response pairs from scratch
  - Example: Databricks Dolly-15K
Template Conversion
  - Existing labeled NLP datasets (e.g., SQuAD) rewritten into instruction format
  - Example: FLAN
Synthetic Generation
  - A stronger teacher LLM (e.g., Llama 3.1 405B, GPT-4) generates instructions, answers, or both
  - Example: Alpaca (52K examples from text-davinci-003)
Hybrid Pipeline
  - Small gold set → synthetic expansion → validation/filtering → final IFT dataset
  - Example: Self-Instruct (175 seed tasks → 52K, filtered automatically)
IFT data is commonly stored as JSONL (one record per line) and loaded directly with Hugging Face load_dataset("json", ...)

<!-- slide:9 -->
## Slide 9: Dataset schema

Context : The Eiffel Tower is located in Paris, France.
It was constructed between 1887 and 1889.
It stands 330 metres tall.
Question : When was the Eiffel Tower built?
Answer : between 1887 and 1889
{
"instruction" : "Answer the question using only the information in the context. If the answer is not present, say 'The answer is not present in the provided context.'",
"input" : "Context: The Eiffel Tower is located in Paris, France. It was constructed between 1887 and 1889. It stands 330 metres tall.\n\nQuestion: When was the Eiffel Tower built?",
"output" : "The Eiffel Tower was built between 1887 and 1889.",
"task_type" : "question_answering",
"source_dataset" : "squad_v2"
}
<s>[INST] Answer the question using only the information in the context.
If the answer is not present, say 'The answer is not present in the provided context.'
Context: The Eiffel Tower is located in Paris, France.
It was constructed between 1887 and 1889. It stands 330 metres tall.
Question: When was the Eiffel Tower built? [/INST]
The Eiffel Tower was built between 1887 and 1889.</s>
Raw Data (from SQuAD 2.0)
Stored Schema (model-agnostic JSON), never changes regardless of which model you train
Template Rendering (model-specific)
Mistral Instruct

<!-- slide:10 -->
## Slide 10: SELF-INSTRUCT

A semi-automated process for instruction-tuning a pretrained LM using instructional signals from the model itself, Base model – GPT-3
Given: 175 seed tasks with 1 instruction and 1 instance per task
Objective: Generate new instructions, Generate examples for each instruction
Classify whether the generated instruction is a classification task
SELF-INSTRUCT: Aligning Language Models with Self-Generated Instructions

<!-- slide:11 -->
## Slide 11: Parameter efficient fine-tuning (PEFT) Why? GPUs don’t grow on trees

As models get larger and larger, full fine-tuning becomes infeasible to train on consumer hardware
Storing and deploying fine-tuned models independently for each downstream task becomes very expensive as fine-tuned models are the same size as the original pretrained model.

<!-- slide:12 -->
## Slide 12: Parameter efficient fine-tuning (PEFT)

PEFT: Adapt large pretrained models by tuning only a small subset of parameters
Three Categories
  - Addition: Add trainable modules, Prompt tuning, Prefix tuning, Adapters
  - Selective tuning: Tune selected existing parameters, Layer freezing, BitFit, Diff pruning
  - Reparameterization: Learn efficient update forms, LoRA
Image Credit :CMU : Large Language Models: Methods and Applications
Image Credits : https://magazine.sebastianraschka.com/p/finetuning-llms-with-adapters

<!-- slide:13 -->
## Slide 13: Adapters

Adapters are lightweight trainable modules inserted into a pretrained transformer.
The pretrained backbone remains frozen; only adapter parameters are optimized.
A standard bottleneck adapter performs down-projection, nonlinearity, and up-projection with a residual connection
https://magazine.sebastianraschka.com/p/finetuning-llms-with-adapters

<!-- slide:14 -->
## Slide 14

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:15 -->
## Slide 15: Regular Finetuning

Weight update
ΔW=α(−∇LW)
W′=W+ΔW
Alternatively, we can keep the weight update matrix separate and compute the outputs as follows:
h=W x+ΔW x
Problem: W is huge (e.g., 4096x4096), which means W is also huge. Training this W directly is Full Finetuning

<!-- slide:16 -->
## Slide 16

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:17 -->
## Slide 17: Low-Rank Adaptation

To store this matrix, we need to save 9 numbers
But look closer at the relationship between the rows
  - Row 2 is exactly 2 X Row 1 and row 3 is exactly 0.5 X Row 1
  - There is actually only one unique row of information here (10, 20, 30)
  - Matrix Size is 3 X 3but Rows are dependent, so the matrix rank is 1
LoRA exploits this
Related to PCA and SVD, where we approximate a high-dim matrix or dataset using a lower-dim representation

<!-- slide:18 -->
## Slide 18: Low Rank Adapters - LoRA

Pre-trained weight matrix : W∈RA×B
Decompose weight update matrix into two smaller matrices:
ΔW=WA WB, where WA∈RA×r and WB∈Rr×B
Keep the original weight W frozen and only train the new matrices called LORA weights WA and WB

<!-- slide:19 -->
## Slide 19: Example

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:20 -->
## Slide 20: LoRA finetuning process

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:21 -->
## Slide 21: Multi-tenant serving - LoRA

*[No extractable text on this page/slide — image or diagram only]*

<!-- slide:22 -->
## Slide 22: Quantization

Quantization is the process of reducing the precision of a model's parameters (e.g., from 32-bit floating point to 8-bit integer) to reduce model size and latency

<!-- slide:23 -->
## Slide 23: QLoRA

QLoRA = LoRA on a 4-bit quantized base model
Store the frozen base model in 4-bit; train LoRA adapters in 16-bit (BF16)
Compute in 16-bit: 4-bit weights are dequantized to BF16 on the fly for each matrix multiplication; gradients flow through them into the LoRA weights
Result: 65B model fine-tuned on a single 48 GB GPU, matching 16-bit fine-tuning performance
Three techniques that make this work:
4-bit NormalFloat (NF4)
  - Weights are roughly normally distributed, so the 16 levels are placed at normal-distribution quantiles; more levels near zero, where most weights are
Double Quantization
  - Each block of 64 weights needs an FP32 scale constant (0.5 bits/param overhead)
  - Quantizing these constants to 8-bit cuts this to ~0.127 bits/param (~3 GB saved on a 65B model)
Paged Optimizers
  - Optimizer states use CUDA unified memory and move to CPU RAM when GPU memory spikes (e.g., long sequences), preventing out-of-memory crashes

<!-- slide:24 -->
## Slide 24

QLoRA Fine-tuning
Compression: The pretrained base model is stored frozen in 4-bit NF4 format.
LoRA matrices: Small trainable matrices A and B are added in higher precision: BF16 by default; FP16 on GPUs without BF16 support (e.g., T4).
Forward pass: 4-bit weights are dequantized on the fly to BF16 for each matrix multiplication, then discarded; only the 4-bit copy stays in memory.
Backward pass: Gradients flow through the frozen weights, but only the LoRA weights A and B are updated.
Benefit: Memory-efficient fine-tuning with performance close to 16-bit LoRA or full fine-tuning.
QLoRA = LoRA with a 4-bit quantized base model. The LoRA matrices are identical to standard LoRA and are kept in BF16.
h
+
Pretrained weights
W ∈ ℝd×k
4-bit NF4 · frozen
B = 0
r
A ~ N(0, σ²)
BF16 · trainable
x
Diagram adapted from NVIDIA NeMo QLoRA documentation

<!-- slide:25 -->
## Slide 25: Model Merging: Combining Fine-Tuned Models

Model merging combines two or more compatible fine-tuned models or adapters into a single model.
It is most effective when the models share the same base architecture, and often the same base checkpoint.
Unlike ensembling, merging produces one deployable model, so inference cost does not scale with the number of source models.
A simple example is linear weight averaging, where corresponding parameters from multiple fine-tuned models are averaged.
Model Soups paper showed that averaging multiple fine-tuned models can improve accuracy and robustness without increasing inference time.
Model soups: averaging weights of multiple fine-tuned modelsimproves accuracy without increasing inference time
Image credits : https://lightning.ai/lightning-ai/templates/efficient-linear-model-merging-for-llms?section=featured

<!-- slide:26 -->
## Slide 26: References

Book chapters:
Hands-On Large Language Models: Language Understanding and Generation Book by Jay Alammar and Maarten Grootendorst – Ch 12
Speech and Language Processing by Daniel Jurafsky and James H. Martin - Ch -7 and 10
Web references:
https://huggingface.co/docs/transformers/training
https://huggingface.co/docs/peft/main/package_reference/lora
https://huggingface.co/docs/trl/sft_trainer
https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms
https://github.com/NVIDIA-NeMo/Curator
https://lightning.ai/pages/community/tutorial/lora-llm/
https://lightning.ai/pages/community/article/understanding-llama-adapters/
https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms
https://magazine.sebastianraschka.com/p/llm-research-insights-instruction
https://lightning.ai/pages/community/article/understanding-llama-adapters/

<!-- slide:27 -->
## Slide 27: References

Research Papers:
Prefix-Tuning: Optimizing Continuous Prompts for Generation
Parameter-Efficient Transfer Learning for NLP
Multitask Prompted Training Enables Zero-shot Task Generalization
LORA: LOW-RANK ADAPTATION OF LARGE LANGUAGE MODELS
QLORA:Efficient Finetuning of Quantized LLMs
Model soups: averaging weights of multiple fine-tuned modelsimproves accuracy without increasing inference time
cross task generalization via natural language crowdsourcing instructions
Question Answering on SQuAD 2.0 Dataset
SELF-INSTRUCT: Aligning Language Models with Self-Generated Instructions
SUPER-NATURALINSTRUCTIONS: Generalization via Declarative Instructions on 1600+ NLP Tasks
The Power of Scale for Parameter-Efficient Prompt Tuning
LLAMA-ADAPTER: EFFICIENT FINE-TUNING OF LARGE LANGUAGE MODELS WITH ZERO-INITIALIZED ATTENTION
