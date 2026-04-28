import torch

print("🔍 Checking PyTorch GPU Connection...\n")

if torch.cuda.is_available():
    print("✅ GPU detected and ready for AI!")
    print(f"🎮 GPU Name: {torch.cuda.get_device_name(0)}")
    
    # Calculate Total VRAM in GB
    total_vram = torch.cuda.get_device_properties(0).total_memory / (1024**3)
    print(f"💾 Total VRAM: {total_vram:.2f} GB")
    
    print("-" * 40)
    if total_vram >= 8.0:
        print("🚀 Awesome! You have plenty of VRAM to run Mistral locally.")
    elif total_vram >= 6.0:
        print("⚠️ You have enough VRAM, but it's tight. Close Chrome and other apps before running Mistral.")
    else:
        print("🐢 Warning: Your VRAM is low. Mistral will spill into system RAM and generate text much slower.")
        
else:
    print("❌ No GPU detected by PyTorch.")
    print("The model will run entirely on your CPU (system RAM), which will be extremely slow.")