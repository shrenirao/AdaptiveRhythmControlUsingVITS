# Adaptive Rhythm Control Using VITS

## Overview

Adaptive Rhythm Control Using VITS is a research-oriented Text-to-Speech (TTS) project focused on improving speech timing and rhythm generation for Automatic Dubbing Systems.

The project extends the Variational Inference Text-to-Speech (VITS) architecture by introducing adaptive rhythm control mechanisms that allow generated speech to better align with target timing constraints while maintaining naturalness and intelligibility.

This work was developed as part of an Automatic Dubbing System initiative at IIIT Hyderabad.

---

## Problem Statement

Modern Text-to-Speech systems generate highly natural speech but often provide limited control over rhythm and timing.

In automatic dubbing applications, synthesized speech must not only sound natural but also synchronize accurately with video segments, subtitles, and target speaking durations.

The objective of this project is to improve speech-video synchronization by incorporating rhythm-aware duration control into the VITS architecture.

---

## Key Features

* Adaptive rhythm-aware speech synthesis
* Improved speech timing control
* Enhanced synchronization for automatic dubbing
* VITS-based end-to-end Text-to-Speech generation
* English language speech synthesis
* Research-focused implementation and evaluation

---

## Architecture

![Adaptive Rhythm Control Architecture](./images/architecture.png)

### Workflow

1. Input text is processed by the Text Encoder.
2. Linguistic representations are extracted.
3. Adaptive Rhythm Controller adjusts duration-related information.
4. Modified durations are passed through the VITS duration prediction mechanism.
5. Latent representations are generated.
6. The decoder synthesizes waveform output.
7. Final speech output is produced with improved timing alignment.

---

## My Contributions

* Studied and analyzed the VITS architecture and duration prediction mechanisms.
* Investigated rhythm and prosody control challenges in automatic dubbing.
* Designed and integrated adaptive rhythm control techniques into the speech generation pipeline.
* Improved timing alignment between generated speech and target duration constraints.
* Conducted experiments to evaluate synchronization quality and speech naturalness.
* Assisted in integrating the module into a larger Automatic Dubbing System.

---

## Comparison with Original VITS

| Feature                         | Original VITS | Adaptive Rhythm Control VITS |
| ------------------------------- | ------------- | ---------------------------- |
| End-to-End TTS                  | ✓             | ✓                            |
| Natural Speech Generation       | ✓             | ✓                            |
| Stochastic Duration Prediction  | ✓             | ✓                            |
| Rhythm Adaptation               | ✗             | ✓                            |


---

## Results

The proposed approach demonstrated improved timing control compared to baseline VITS while preserving speech quality.

### Evaluation Metrics

| Metric                   | Baseline VITS | Proposed Method |
| ------------------------ | ------------- | --------------- |
| Timing Alignment Error   | TBD           | TBD             |
| Speech Naturalness (MOS) | TBD           | TBD             |
| Synchronization Score    | TBD           | TBD             |

*Replace the above values with actual experimental results.*

---



## Technologies Used

* Python
* PyTorch
* VITS
* NumPy
* Librosa
* Matplotlib
* Deep Learning
* Speech Processing

---

## Applications

* Automatic Dubbing Systems
* Speech Synchronization
* Media Localization
* Audiobook Generation
* Assistive Speech Technologies
* Content Creation Pipelines

---

## Future Work

* Multi-speaker rhythm adaptation
* Multilingual speech synthesis
* Real-time dubbing support
* Emotion-aware rhythm control

---

## Acknowledgements

This project builds upon the VITS (Variational Inference Text-to-Speech) framework developed by the original authors.

Original VITS Repository:
https://github.com/jaywalnut310/vits

---

## Citation

If you use this work in your research, please cite both the original VITS paper and this implementation.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Akshara0808/AdaptiveRhythmControlUsingVITS.git
cd AdaptiveRhythmControlUsingVITS
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project
## Interface

A lightweight frontend has been developed to interact with the Adaptive Rhythm Control pipeline and generate speech outputs.

### Start Backend

```bash
cd backend
uvicorn app:app --reload
```

Backend will be available at:

```text
http://127.0.0.1:8000
```

### Start Frontend

Open a new terminal and run:

```bash
python run.py
```





