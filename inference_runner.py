
import torch
import soundfile as sf
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import os
import time
from text import text_to_sequence
import commons


def get_text(text, hps):
    text_norm = text_to_sequence(text, hps.data.text_cleaners)
    if hps.data.add_blank:
        text_norm = commons.intersperse(text_norm, 0)
    return torch.LongTensor(text_norm)


def find_target_indices(input_ids, target_ids):
    if isinstance(input_ids, torch.Tensor):
        input_ids = input_ids.cpu().numpy().flatten()
    if isinstance(target_ids, torch.Tensor):
        target_ids = target_ids.cpu().numpy().flatten()

    target_len = len(target_ids)
    indices = []

    for i in range(len(input_ids) - target_len + 1):
        if (input_ids[i:i + target_len] == target_ids).all():
            indices.extend(range(i, i + target_len))
            break

    return indices


def run_inference(text, target_word, factor, net_g, hps, device):

    print("INSIDE ENGINE:", text, target_word, factor)

    # ---------- TEXT PROCESSING ----------
    stn_tst = get_text(text, hps)
    x_tst = stn_tst.unsqueeze(0).to(device)
    x_tst_lengths = torch.LongTensor([stn_tst.size(0)]).to(device)

    sid = torch.LongTensor([0]).to(device) if net_g.n_speakers > 0 else None

    # ---------- ORIGINAL AUDIO ----------
    with torch.no_grad():
        original_audio = net_g.infer(
            x_tst,
            x_tst_lengths,
            sid=sid,
            noise_scale=0.667,
            noise_scale_w=0.8,
            length_scale=1,
            target_indices=None,
            factor=1.0
        )[0][0, 0].cpu().numpy()

    original_audio = original_audio / max(abs(original_audio))

    # ---------- TARGET WORD ----------
    target_ids = get_text(target_word, hps)
    target_indices = find_target_indices(x_tst.squeeze(0), target_ids)

    print("TARGET INDICES:", target_indices)

    # ---------- MODIFIED AUDIO ----------
    with torch.no_grad():
        modified_audio = net_g.infer(
            x_tst,
            x_tst_lengths,
            sid=sid,
            noise_scale=0.667,
            noise_scale_w=0.8,
            length_scale=1,
            target_indices=target_indices,
            factor=factor
        )[0][0, 0].cpu().numpy()

    modified_audio = modified_audio / max(abs(modified_audio))

    # ✅ RETURN AUDIO ARRAYS (NOT FILES)
    return original_audio, modified_audio, hps.data.sampling_rate