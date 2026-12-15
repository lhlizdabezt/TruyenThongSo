"""Check the saved BER table, reference quantizer and six-bit parity example."""

import math
from pathlib import Path
import re
import struct
import wave

ROOT = Path(__file__).resolve().parents[1]
TEAM = ROOT / "Nhom5_DoAnTTS"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_ber():
    table = next((ROOT / "Chapter4").glob("*/Problem4.m")).read_text(encoding="utf-8")
    for method in ("BASK", "BPSK", "BFSK"):
        match = re.search(rf"P_error_theo_{method}\s*=\s*\[([^\]]+)\]", table)
        values = [float(item) for item in match[1].split()]
        require(len(values) == 5, "Unexpected number of SNR points")
        for db, saved in zip(range(0, 9, 2), values):
            ratio = 10 ** (db / 10)
            scale = 1 if method == "BPSK" else 0.5
            expected = 0.5 * math.erfc(math.sqrt(ratio * scale))
            require(abs(saved - expected) <= 0.00005, f"Check {method} at {db} dB")
    print("All 15 saved theoretical BER values match to four decimal places.")


def quantize(sample, step):
    # Reproduce the assignment's exact half-step and tie rules.
    nearest = math.copysign(math.floor(abs(sample / step) + 0.5) * step, sample)
    residual = sample - nearest
    delta = step / 2 if residual >= 0 else -step / 2
    return nearest + (delta if abs(residual) < step / 2 else -delta)


def check_speech():
    with wave.open(str(TEAM / "Project1/MaleSpeech-16-4-mono-20secs.wav"), "rb") as audio:
        require((audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) == (4000, 1, 2),
                "Expected mono, 16-bit PCM sampled at 4 kHz")
        samples = [v / 32768 for v, in struct.iter_unpack("<h", audio.readframes(6001))]
    require(len(samples) == 6001, "Short recording")
    peak, mu, a = 0.5625, 255, 87.6
    step = peak / 15
    scale = 1 + math.log(a)
    energy = sum(x * x for x in samples)
    noise = [0.0, 0.0, 0.0]
    for x in samples:
        sign = (x > 0) - (x < 0)
        ratio = abs(x) / peak
        compressed_mu = sign * peak * math.log(1 + mu * ratio) / math.log(1 + mu)
        y_mu = quantize(compressed_mu, step)
        x_mu = math.copysign(peak / mu * (math.exp(abs(y_mu) * math.log(1 + mu) / peak) - 1), y_mu)
        compressed_a = sign * peak * (a * ratio if ratio < 1 / a else 1 + math.log(a * ratio)) / scale
        y_a = quantize(compressed_a, step)
        level = abs(y_a) / peak
        expanded = level * scale if level < 1 / scale else math.exp(level * scale - 1)
        x_a = math.copysign(peak * expanded / a, y_a)
        for i, output in enumerate((quantize(x, step), x_mu, x_a)):
            noise[i] += (output - x) ** 2
    snr = [10 * math.log10(energy / value) for value in noise]
    print("Uniform, mu-law and A-law SNR in dB:", *(f"{value:.6f}" for value in snr))
    for value, saved in zip(snr, (19.260284, 19.211142, 19.464693)):
        require(abs(value - saved) <= 0.0000005, "Speech SNR differs from the saved result")
    return snr


def check_decoder():
    text = (TEAM / "Project4/DoAn4.m").read_text(encoding="utf-8")
    matrix = re.search(r"\bH\s*=\s*\[([^\]]+)\]", text)[1]
    h = [list(map(int, row.split())) for row in matrix.split(";")]
    require(len(h) == 4 and all(len(row) == 6 for row in h), "Unexpected parity matrix")

    def syndrome(bits):
        return [sum(a * b for a, b in zip(row, bits)) % 2 for row in h]

    codewords = 0
    for number in range(64):
        word = [int(bit) for bit in f"{number:06b}"]
        if any(syndrome(word)):
            continue
        codewords += 1
        for index in range(6):
            damaged = word.copy()
            damaged[index] ^= 1
            checks = syndrome(damaged)
            votes = [sum(a * b for a, b in zip(column, checks)) for column in zip(*h)]
            require(votes.count(max(votes)) == 1, "Ambiguous error location")
            damaged[votes.index(max(votes))] ^= 1
            require(damaged == word, f"Incorrect repair at bit {index + 1}")
    require(codewords == 8, "Expected eight valid words")
    print("All 48 single-bit corruptions recovered across eight valid codewords.")


if __name__ == "__main__":
    check_ber()
    if (TEAM / "Project1/MaleSpeech-16-4-mono-20secs.wav").is_file():
        check_speech()
    else:
        print("Speech check skipped. Use a full repository checkout to include the reference WAV.")
    check_decoder()
