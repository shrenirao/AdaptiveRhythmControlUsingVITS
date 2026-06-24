import sys
import os
import torch
import soundfile as sf

# ✅ Add VITS repo path
sys.path.append(r"C:\Users\MIKKY\vits-main\vits-main")

from models import SynthesizerTrn
from text.symbols import symbols
import utils

from inference_runner import run_inference

# ✅ Device
device = "cpu"

# ✅ Load config
hps = utils.get_hparams_from_file(
    r"C:\Users\MIKKY\vits-main\vits-main\configs\ljs_base.json"
)

# ✅ Initialize model
net_g = SynthesizerTrn(
    len(symbols),
    hps.data.filter_length // 2 + 1,
    hps.train.segment_size // hps.data.hop_length,
    **hps.model
)

net_g.to(device)
net_g.eval()

# ✅ Load checkpoint
checkpoint_path = r"C:\Users\MIKKY\vits-main\vits-main\pretrained_ljs.pth"
checkpoint = torch.load(checkpoint_path, map_location=device)
net_g.load_state_dict(checkpoint["model"])

print("✅ VITS Model Loaded (CPU)")


# =========================================================
# ✅ MAIN FUNCTION CALLED BY FastAPI
# =========================================================

def generate_audio(text, target_word, factor, original_path, modified_path):
    """
    Generates original + modified audio and saves them to given paths
    """

    print("🔊 GENERATING AUDIO...")
    print("TEXT:", text)
    print("TARGET WORD:", target_word)
    print("FACTOR:", factor)

    try:
        # ✅ Run inference (returns numpy arrays)
        original_audio, modified_audio, samplerate = run_inference(
            text,
            target_word,
            factor,
            net_g,
            hps,
            device
        )

        # ✅ Safety check
        if original_audio is None or modified_audio is None:
            raise ValueError("Audio generation failed (None returned)")

        # ✅ Normalize (extra safety)
        original_audio = original_audio / max(abs(original_audio))
        modified_audio = modified_audio / max(abs(modified_audio))

        # ✅ Save files
        sf.write(original_path, original_audio, samplerate)
        sf.write(modified_path, modified_audio, samplerate)

        print("✅ Audio saved successfully:")
        print("Original:", original_path)
        print("Modified:", modified_path)

    except Exception as e:
        print("❌ ERROR in generate_audio:", str(e))
        raise e