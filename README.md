# Digital communications in MATLAB

The chapter exercises follow a signal through additive white Gaussian noise (AWGN), matched filtering and symbol decisions. Two Group 5 projects explore speech quantization and error correction with a six-bit low-density parity-check (LDPC) code.

[Group report](Nhom5_DoAnTTS/Nhom5_DoAnTTS.pdf) | [Presentation](Nhom5_DoAnTTS/Nhom5_Slide_DoAnTTS.pdf) | [Release and checksums](https://github.com/lhlizdabezt/TruyenThongSo/releases/latest)

## Reproduce the calculations

The [calculation guide](assets/portfolio-motion.svg) summarizes the three checks. Run the [independent Python check](scripts/check_coursework.py) from the repository root with Python 3.9 or later. It uses the standard library.

```sh
python scripts/check_coursework.py
```

The script checks 15 theoretical bit error rates (BERs) and all 48 single-bit error patterns across the eight valid codewords. A full checkout also includes the speech recording for the three signal-to-noise ratio (SNR) calculations. The compact release archive skips that calculation when the recording is absent.

## Signal detection

| Exercise | Method | Compare |
|---|---|---|
| [Binary waveforms](Chapter3/22207056_LuongHaiLong/Question1.m) | Transmit ten random bits with 20 samples per bit | Transmitted waveform, noise and received signal |
| [Matched filter](Chapter3/22207056_LuongHaiLong/Question2.m) | Sample the filter output at the end of each bit interval | Simulated error fraction and analytical probability |
| [BASK, BPSK and BFSK](Chapter4/22207056_LuongHaiLong) | Generate passband signals and detect the received bits | Run Problems 1–3 for new simulations. [Problem 4](Chapter4/22207056_LuongHaiLong/Problem4.m) plots previously saved values. |
| [Gray-coded QPSK](Chapter4QPSK/22207056_LuongHaiLong/QPSK.m) | Project each received symbol onto two orthogonal carriers and choose the nearest point | Simulated BER and the coherent QPSK reference for 5,000 bits at each of four energy ratios |

![Theoretical bit error rates at 0 dB for BPSK, on-off BASK, and orthogonal BFSK are 0.0786, 0.1587, and 0.1587.](assets/digital-comms-motion.svg)

The Python check evaluates each formula at $E_b/N_0$ values of 0, 2, 4, 6, and 8 dB and compares all 15 results with the four-decimal table in Problem 4. These values are theoretical predictions. The simulated error fractions depend on the sampled noise and transmitted bits.

## Speech companding

[Project 1](Nhom5_DoAnTTS/Project1/Project1.m) uses the first 6,001 samples of a 4 kHz mono recording, including both endpoints of the 1.5-second interval. The course quantizer uses a reference amplitude of 0.5625 and a step size of 0.0375. Each SNR compares the input energy with the squared reconstruction error.

| Method | Parameter | SNR (dB) |
|---|---|---:|
| Uniform quantization | Direct input | 19.260284 |
| Mu-law | $\mu=255$ | 19.211142 |
| A-law | $A=87.6$ | 19.464693 |

A-law gave the highest SNR on this excerpt, about 0.20 dB above uniform quantization. A different recording or quantizer can change the ordering.

![Input speech and the uniformly quantized samples](Nhom5_DoAnTTS/Project1/project1_uniform.png)

The uniform quantizer spaces the reconstruction levels evenly. Compare its output with the [mu-law](Nhom5_DoAnTTS/Project1/project1_mu.png) and [A-law](Nhom5_DoAnTTS/Project1/project1_a.png) compression and expansion plots.

## Error correction

The [MATLAB decoder](Nhom5_DoAnTTS/Project4/DoAn4.m) starts with the transmitted word `001011` and receives `101011`. The syndrome is `1010`, so checks 1 and 3 fail. Bit 1 participates in both checks and receives two votes. Flipping that bit restores `001011`.

![Tanner graph with six variable nodes and four parity checks](Nhom5_DoAnTTS/Project4/tanner_ldpc.png)

The Python check reads the matrix from the MATLAB file, enumerates all 64 words and selects the eight with zero syndrome. It flips each of the six bits in turn and checks the unique largest vote. The test covers single-bit errors for this matrix only.

## Run the MATLAB scripts

1. Clone the repository and open the desired exercise directory in MATLAB. The passband simulations use `qfunc` and `biterr` from Communications Toolbox.
2. Run the selected script. Keep the WAV file beside `Project1.m`. Both group projects save figures beside their source, so use a working copy to preserve the original plots.
3. Compare the plots and printed arrays with the table or the group report. Run `python scripts/render_tanner_ldpc.py` with Matplotlib installed to regenerate the labeled graph.

## Frequently asked questions

**Why does the simulated BER change?** New runs draw random bits and noise. Compare several runs with the analytical curve and record the number of transmitted bits.

**Does a zero syndrome prove that the intended codeword was recovered?** It proves that the decoded word satisfies all parity checks. Multiple errors can produce another valid word. The tests compare the decoded result with the transmitted word.

**What can I check without MATLAB?** The Python script tests the analytical BER table, the reference quantizer and the small parity matrix. The passband Monte Carlo simulations require a separate run.

[Luong Hai Long](https://github.com/lhlizdabezt) | [LinkedIn](https://www.linkedin.com/in/lhlizdabezt) | [Email](mailto:luonghailong.work@gmail.com)
