<div align="center">

# 🤖 LLM Fine-Tuning Pipeline

![Typing SVG](https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=600&size=32&duration=3000&pause=1000&color=F59E0B&center=true&vCenter=true&multiline=true&repeat=true&width=800&height=120&lines=Fine-Tune+LLaMA+Models+🚀;Automated+Data+Conversion+📊;Google+Colab+T4+GPU+⚡;GGUF+Export+Support+📦)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![LLaMA](https://img.shields.io/badge/LLaMA-3.2-00A4E4?style=for-the-badge&logo=meta&logoColor=white)
![Unsloth](https://img.shields.io/badge/Unsloth-Fast_Training-5C3EE8?style=for-the-badge&logo=rocket&logoColor=white)
![Colab](https://img.shields.io/badge/Google_Colab-T4_GPU-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

<p align="center">
  <strong>🎯 Complete pipeline for fine-tuning LLaMA models with automated data conversion, LoRA optimization, and multi-quantization GGUF export</strong>
</p>

<p align="center">
  <a href="#-features"><strong>Features</strong></a> ·
  <a href="#-installation"><strong>Installation</strong></a> ·
  <a href="#-quick-start"><strong>Quick Start</strong></a> ·
  <a href="#-usage"><strong>Usage</strong></a> ·
  <a href="#-data-conversion"><strong>Data Conversion</strong></a> ·
  <a href="#-documentation"><strong>Docs</strong></a>
</p>

<br/>

> 🎓 **PERFECT FOR LEARNING** - A complete, production-ready pipeline for fine-tuning large language models with best practices and optimizations for Google Colab T4 GPU.

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="line" width="100%">

</div>

---

## 🎯 Features

<div align="center">

|              Feature              | Description                                                         | Status |
| :--------------------------------: | :------------------------------------------------------------------ | :----: |
|     🔄**Auto Data Conversion**     | Convert any JSON format to training-ready Input/Output format      |   ✅   |
|    🚀**Fast Fine-Tuning**    | Optimized LoRA training with Unsloth (2-5x faster)                 |   ✅   |
|  💾**Multi-Quantization**  | Export to Q4_K_M, Q5_K_M, Q8_0, and F16 GGUF formats               |   ✅   |
|     ⚡**T4 GPU Optimized**     | Memory-efficient 4-bit quantization for free Colab tier            |   ✅   |
|    📊**Smart Field Detection**    | Automatically detects input/output fields in your dataset          |   ✅   |
| 🎓**Complete Pipeline** | From raw data to deployable GGUF models in one notebook            |   ✅   |
|    🔍**Data Validation**    | Preview and validate conversions before training                   |   ✅   |
|    💡**Beginner Friendly**    | Step-by-step guide with detailed explanations                      |   ✅   |
|     🌐**Model Deployment**     | Ready for LM Studio, Ollama, and other inference engines           |   ✅   |
|     📈**Training Metrics**     | Real-time monitoring of loss, speed, and performance               |   ✅   |
|     🛡️**Error Handling**     | Robust error checking and helpful error messages                   |   ✅   |

</div>

<br/>

## 📦 What's Included

```
Finetune_llm/
├── Data_converter.py          # Universal JSON converter with auto-detection
├── fine_tune.ipynb             # Complete fine-tuning pipeline for Colab
├── Reference_data.json            # Example dataset (2500+ entries)
└── README.md                   # This file
```

<br/>

## 🚀 Quick Start

### Option 1: Google Colab (Recommended)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/yugeshsivakumar/Finetune_llm/blob/main/fine_tune.ipynb)

1. **Click the badge above** to open the notebook in Google Colab
2. **Select Runtime → Change runtime type → T4 GPU**
3. **Run all cells** - The notebook will guide you through each step
4. **Download your models** from Google Drive

### Option 2: Local Setup

```bash
# Clone the repository
git clone https://github.com/yugeshsivakumar/Finetune_llm.git
cd Finetune_llm

# Install dependencies
pip install -r requirements.txt

# Convert your data
python Data_converter.py your_data.json

# Upload to Colab and run fine_tune.ipynb
```

<br/>

## 📋 Prerequisites

### For Google Colab (Recommended)
* **Google Account** (free tier is sufficient)
* **T4 GPU Runtime** (available in free tier)
* **~15GB Google Drive space** (for saving models)
* **Stable internet connection**

### For Local Development
* **Python 3.8+** installed
* **CUDA-capable GPU** (8GB+ VRAM recommended)
* **PyTorch 2.0+** with CUDA support
* **20GB+ disk space**

<br/>

## 🔄 Data Conversion

### Automatic Conversion

The `Data_converter.py` script intelligently converts any JSON format to the required Input/Output format.

**Supported Input Formats:**

```json
// Format 1: Question-Answer pairs
[
  {
    "question": "What is Python?",
    "answer": "Python is a programming language."
  }
]

// Format 2: Instruction-Response pairs
[
  {
    "instruction": "Explain machine learning",
    "response": "Machine learning is..."
  }
]

// Format 3: Prompt-Completion pairs
[
  {
    "prompt": "Write a poem",
    "completion": "Roses are red..."
  }
]

// Format 4: Custom fields (specify manually)
[
  {
    "user_query": "Hello",
    "bot_reply": "Hi there!"
  }
]
```

**Output Format (Standard):**

```json
[
  {
    "Input": "What is Python?",
    "Output": "Python is a programming language."
  }
]
```

### Running the Converter

**Method 1: Interactive Mode**
```bash
python Data_converter.py
```
Follow the prompts to:
1. Enter your input filename
2. Choose auto-detect or manual field mapping
3. Preview sample conversions
4. Save to output file

**Method 2: Command Line**
```bash
python Data_converter.py your_data.json
```

**Method 3: Within Python**
```python
import json
from Data_converter import convert_to_standard_format

# Load your data
with open('your_data.json', 'r') as f:
    data = json.load(f)

# Convert (auto-detect fields)
converted, input_key, output_key = convert_to_standard_format(data)

# Save converted data
with open('converted_data.json', 'w') as f:
    json.dump(converted, f, indent=2)
```

### Features of Data Converter

✅ **Auto-Detection**: Automatically identifies input/output fields  
✅ **Manual Override**: Specify custom field names if needed  
✅ **Sample Preview**: Shows sample conversions before saving  
✅ **Error Handling**: Clear error messages and suggestions  
✅ **Batch Processing**: Handles both single objects and arrays  
✅ **UTF-8 Support**: Preserves special characters and emojis  

<br/>

## 🎓 Fine-Tuning Guide

### Step-by-Step Process

#### 1️⃣ Prepare Your Dataset

```bash
# Convert your data to the required format
python Data_converter.py your_raw_data.json

# This creates: data.json (ready for training)
# Rename it to dataset.json for the notebook
```

#### 2️⃣ Upload to Google Colab

1. Open the `fine_tune.ipynb` notebook in Colab
2. Mount Google Drive (Step 0)
3. Upload your `dataset.json` to Colab or Drive (or rename data.json to dataset.json)
4. Update the dataset path in Step 3:

```python
# In the notebook (Step 3)
with open('dataset.json', 'r') as f:  # Update this path if needed
    data = json.load(f)
```

#### 3️⃣ Select GPU Runtime

```
Runtime → Change runtime type → Hardware accelerator → T4 GPU
```

#### 4️⃣ Run the Pipeline

Run cells sequentially:
- **Step 0**: Mount Drive & Check GPU
- **Step 1**: Install dependencies (~5 minutes)
- **Step 2**: Import libraries
- **Step 3**: Load your dataset
- **Step 4**: Format with Alpaca template
- **Step 5**: Load LLaMA 3.2 model (~2 minutes)
- **Step 6**: Configure LoRA adapters
- **Step 7**: Set training parameters
- **Step 8**: Train the model (~10-30 minutes)
- **Step 9**: Test inference
- **Step 10**: Save 16-bit model
- **Step 11**: Convert to GGUF formats (~10 minutes)
- **Step 12**: Save to Google Drive

#### 5️⃣ Download Your Models

Models will be saved in your Google Drive:
- `OneAI-LLaMA-3.2-3B-F16.gguf` (~6.5 GB)
- `OneAI.Q4_K_M.gguf` (~2.0 GB) ⭐ Recommended
- `OneAI.Q5_K_M.gguf` (~2.4 GB)
- `OneAI.Q8_0.gguf` (~3.5 GB)

<br/>

## ⚙️ Configuration Options

### Model Selection

The notebook supports multiple LLaMA 3.2 variants:

```python
# In Step 5 of fine_tune.ipynb
model_name = "unsloth/Llama-3.2-3B-Instruct"  # Default (Recommended)
# model_name = "unsloth/Llama-3.2-1B-Instruct"  # Faster, less capable
```

### LoRA Configuration

Adjust in Step 6:

```python
model = FastLanguageModel.get_peft_model(
    model,
    r=8,              # LoRA rank (4-64, higher = more parameters)
    lora_alpha=16,    # Scaling factor (usually 2x rank)
    lora_dropout=0,   # Dropout rate (0 for speed)
    target_modules=[  # Which layers to fine-tune
        "q_proj", "k_proj", "v_proj", "o_proj",
        "gate_proj", "up_proj", "down_proj",
    ],
)
```

### Training Parameters

Modify in Step 7:

```python
args = TrainingArguments(
    per_device_train_batch_size=4,      # Increase if you have more VRAM
    gradient_accumulation_steps=4,      # Effective batch size = 4 x 4 = 16
    warmup_steps=5,                     # Learning rate warmup
    num_train_epochs=3,                 # Number of passes through dataset
    learning_rate=2e-4,                 # Learning rate
    fp16=not torch.cuda.is_bf16_supported(),  # Mixed precision training
    logging_steps=1,                    # Log every N steps
    save_strategy="epoch",              # When to save checkpoints
)
```

### Quantization Options

Choose in Step 11:

```python
quantization_methods = [
    "q4_k_m",  # 2.0 GB - Best balance (Recommended)
    "q5_k_m",  # 2.4 GB - Higher quality
    "q8_0",    # 3.5 GB - Maximum quality
]
```

<br/>

## 📊 Understanding the Output

### Training Metrics

During training, you'll see:

```
Epoch 1/3: [=====>....] 50% | Loss: 1.2345 | Speed: 2.5 it/s | ETA: 5m 30s
```

**What to look for:**
- **Loss decreasing**: Model is learning ✅
- **Loss increasing**: Learning rate too high ⚠️
- **Loss not changing**: Dataset too easy or learning rate too low ⚠️

### Expected Performance

| Metric                        | Value         |
| :---------------------------- | :------------ |
| **Training Time (3 epochs)**  | 10-30 minutes |
| **Final Training Loss**       | 0.1-0.5       |
| **Samples/Second**            | 1.5-3.0       |
| **GGUF Conversion Time**      | 5-10 minutes  |
| **Total Pipeline Time**       | 20-50 minutes |

### Resource Usage

| Resource                 | Usage (T4 GPU)          |
| :----------------------- | :---------------------- |
| **GPU Memory**     | 12-14 GB                |
| **System RAM**     | 8-12 GB                 |
| **Disk Space**     | 15-20 GB                |
| **Drive Space**    | 15 GB (for all models)  |

<br/>

## 🎯 Model Deployment

### Using LM Studio

1. Download LM Studio from [lmstudio.ai](https://lmstudio.ai)
2. Import your GGUF file (`OneAI.Q4_K_M.gguf` recommended)
3. Load the model and start chatting

### Using Ollama

```bash
# Create a Modelfile
cat > Modelfile <<EOF
FROM ./OneAI.Q4_K_M.gguf
PARAMETER temperature 0.7
PARAMETER top_p 0.9
EOF

# Create the model
ollama create mymodel -f Modelfile

# Run it
ollama run mymodel "What is your name?"
```

### Using llama.cpp

```bash
# Clone llama.cpp
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
make

# Run inference
./main -m ../OneAI.Q4_K_M.gguf -p "What is your name?" -n 128
```

### Using Python (llama-cpp-python)

```bash
pip install llama-cpp-python

python
>>> from llama_cpp import Llama
>>> llm = Llama(model_path="./OneAI.Q4_K_M.gguf")
>>> output = llm("What is your name?", max_tokens=128)
>>> print(output['choices'][0]['text'])
```

<br/>

## 🔧 Troubleshooting

<details>
<summary><strong>❌ "CUDA out of memory" error</strong></summary>

**Solutions:**

1. Reduce batch size in training arguments:
   ```python
   per_device_train_batch_size=2  # Instead of 4
   ```

2. Reduce LoRA rank:
   ```python
   r=4  # Instead of 8
   ```

3. Use the 1B model instead of 3B:
   ```python
   model_name = "unsloth/Llama-3.2-1B-Instruct"
   ```

4. Restart Colab runtime and try again

</details>

<details>
<summary><strong>❌ Data converter can't detect fields</strong></summary>

**Solutions:**

1. Use manual field specification:
   ```bash
   python Data_converter.py
   # When prompted, choose 'y' for manual mapping
   ```

2. Check your JSON structure:
   ```python
   import json
   with open('your_file.json', 'r') as f:
       data = json.load(f)
       print(data[0].keys())  # Shows available fields
   ```

3. Ensure your JSON is valid:
   ```bash
   python -m json.tool your_file.json
   ```

</details>

<details>
<summary><strong>❌ Training is too slow</strong></summary>

**Solutions:**

1. Verify T4 GPU is enabled:
   ```python
   import torch
   print(torch.cuda.is_available())  # Should be True
   print(torch.cuda.get_device_name())  # Should show "Tesla T4"
   ```

2. Reduce dataset size for testing:
   ```python
   # Take only first 100 samples
   dataset = dataset.select(range(100))
   ```

3. Increase batch size (if you have memory):
   ```python
   per_device_train_batch_size=8
   ```

</details>

<details>
<summary><strong>❌ GGUF conversion fails</strong></summary>

**Solutions:**

1. Ensure llama.cpp is built correctly:
   ```bash
   cd /content/llama.cpp
   make clean && make -j
   ```

2. Check if F16 model exists:
   ```bash
   ls -lh /content/OneAI-LLaMA-3.2-3B-F16.gguf
   ```

3. Try one quantization at a time:
   ```python
   # Comment out other quantizations in Step 11
   quantization_methods = ["q4_k_m"]  # Just this one
   ```

</details>

<details>
<summary><strong>❌ Can't save to Google Drive</strong></summary>

**Solutions:**

1. Ensure Drive is mounted:
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```

2. Check available space:
   ```bash
   df -h /content/drive/MyDrive
   ```

3. Create the directory first:
   ```bash
   mkdir -p /content/drive/MyDrive/FineTune_Models
   ```

4. Download directly from Colab instead:
   ```python
   from google.colab import files
   files.download('/content/OneAI.Q4_K_M.gguf')
   ```

</details>

<details>
<summary><strong>❌ Model gives poor responses</strong></summary>

**Solutions:**

1. **Check dataset quality**: Ensure Input/Output pairs are high-quality
2. **Increase training epochs**:
   ```python
   num_train_epochs=5  # Instead of 3
   ```
3. **Adjust learning rate**:
   ```python
   learning_rate=1e-4  # Lower if loss is unstable
   ```
4. **Use more training data**: At least 100-500 examples recommended
5. **Verify data conversion**: Check if Input/Output mapping is correct

</details>

<br/>

## 📊 Advanced Tips

### Optimizing for Your Use Case

**For Identity Training (like name changes):**
- Use 1000+ diverse variations
- Keep responses consistent
- Train for 3-5 epochs

**For Task-Specific Fine-Tuning:**
- Use 500+ examples per task type
- Include edge cases and variations
- Consider higher LoRA rank (16-32)

**For Conversation Style:**
- Use 1000+ conversation pairs
- Match your desired tone/style
- Consider temperature during inference

### Dataset Best Practices

✅ **Quality over Quantity**: 500 high-quality examples > 5000 poor ones  
✅ **Diversity**: Include various phrasings and scenarios  
✅ **Consistency**: Keep formatting and style uniform  
✅ **Balance**: Equal representation of different use cases  
✅ **Validation**: Manually review a sample of conversions  

### Performance Optimization

```python
# For faster training (but potentially lower quality)
per_device_train_batch_size = 8
gradient_accumulation_steps = 2
num_train_epochs = 2

# For better quality (but slower)
per_device_train_batch_size = 2
gradient_accumulation_steps = 8
num_train_epochs = 5
learning_rate = 1e-4
```

<br/>

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Make your changes**
   - Improve data converter
   - Add new quantization methods
   - Enhance documentation
   - Fix bugs
   - Add examples
4. **Commit your changes**
   ```bash
   git commit -m '✨ Add AmazingFeature'
   ```
5. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
6. **Open a Pull Request**

### Contribution Guidelines

- Follow Python PEP 8 style guide
- Add docstrings to functions
- Test thoroughly before submitting
- Update documentation
- Keep commits atomic and descriptive

<br/>

## 📝 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

<br/>

## 🙏 Acknowledgments

* **Unsloth AI** - [https://github.com/unslothai/unsloth](https://github.com/unslothai/unsloth) - Fast fine-tuning
* **Meta AI** - [https://ai.meta.com/llama/](https://ai.meta.com/llama/) - LLaMA models
* **Hugging Face** - [https://huggingface.co/](https://huggingface.co/) - Model hub & transformers
* **llama.cpp** - [https://github.com/ggerganov/llama.cpp](https://github.com/ggerganov/llama.cpp) - GGUF format
* **Google Colab** - [https://colab.research.google.com/](https://colab.research.google.com/) - Free GPU access
* **LM Studio** - [https://lmstudio.ai/](https://lmstudio.ai/) - Easy model deployment
* **PyTorch** - [https://pytorch.org/](https://pytorch.org/) - Deep learning framework

<br/>

## 📧 Contact & Support

<div align="center">

**Yugesh S** - Developer & Creator

[![Website](https://img.shields.io/badge/Website-yugesh.me-blue?style=for-the-badge)](https://yugesh.me)
[![GitHub](https://img.shields.io/badge/GitHub-yugeshsivakumar-181717?style=for-the-badge&logo=github)](https://github.com/yugeshsivakumar)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-yugeshsivakumar-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/yugeshsivakumar)
[![Email](https://img.shields.io/badge/Email-contact@yugesh.me-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:contact@yugesh.me)

**Project Link:** [https://github.com/yugeshsivakumar/Finetune_llm](https://github.com/yugeshsivakumar/Finetune_llm)

</div>

### Get Help

* 🐛 **Bug Reports:** [Open an Issue](https://github.com/yugeshsivakumar/Finetune_llm/issues/new)
* 💡 **Feature Requests:** [Start a Discussion](https://github.com/yugeshsivakumar/Finetune_llm/discussions)
* 📧 **Email Support:** [contact@yugesh.me](mailto:contact@yugesh.me)
* 📚 **Documentation:** Check the [Unsloth Docs](https://docs.unsloth.ai/)

<br/>

## ⭐ Show Your Support

If this project helped you, please consider:

* ⭐ **Starring the repository**
* 🍴 **Forking for your own projects**
* 📢 **Sharing with others** who might find it useful
* 💬 **Providing feedback** to improve the project
* ☕ **Buying me a coffee** (if you're feeling generous)

<div align="center">

### ⭐ Star this repository if you found it helpful!

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="line" width="100%">

<br/>

![GitHub stars](https://img.shields.io/github/stars/yugeshsivakumar/Finetune_llm?style=social)
![GitHub forks](https://img.shields.io/github/forks/yugeshsivakumar/Finetune_llm?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yugeshsivakumar/Finetune_llm?style=social)

<br/>

**Made with ❤️ and ☕ by [Yugesh S](https://yugesh.me)**

*Happy Fine-Tuning! 🚀*

</div>

---

## 📖 Additional Resources

### Tutorials & Guides
- [Unsloth Documentation](https://docs.unsloth.ai/)
- [LoRA Paper](https://arxiv.org/abs/2106.09685)
- [LLaMA 3.2 Release Blog](https://ai.meta.com/blog/)

### Community & Support
- [Unsloth Discord](https://discord.gg/unsloth)
- [Hugging Face Forums](https://discuss.huggingface.co/)
- [r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)

### Tools & Deployment
- [LM Studio](https://lmstudio.ai/) - GUI for running models
- [Ollama](https://ollama.ai/) - CLI for model management
- [Text Generation WebUI](https://github.com/oobabooga/text-generation-webui) - Web interface

<br/>

<div align="center">

## 🎉 Thank You!

Thank you for using this fine-tuning pipeline. If you build something cool, I'd love to hear about it!

</div>
