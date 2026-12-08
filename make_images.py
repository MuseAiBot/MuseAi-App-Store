#!/usr/bin/env python3
"""Diagrams for MuseAiBot/MuseAi-App-Store. All labels verified from
README.md and catalog/index.json: no application backend; storefront is
HTML/CSS/JavaScript; catalog data is JSON; access controlled by the private
GitHub packages repo; 6 listings at v0.1.0; Windows + Android; PayPal and
Stripe only. House rules honored: no invented payments, ratings, downloads,
permissions or security guarantees."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.expanduser("~/workspace/repo-diagrams/work/clone/MuseAi-App-Store/images")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"; PANEL = "#161b22"; TEXT = "#e6edf3"; MUTED = "#8b949e"
RED = "#f85149"; AMBER = "#d29922"; GREEN = "#3fb950"; BLUE = "#58a6ff"
VIOLET = "#7c5cfc"; PINK = "#f472b6"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG,
    "text.color": TEXT, "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT, "xtick.color": MUTED, "ytick.color": TEXT,
    "font.family": "DejaVu Sans",
})

def box(ax, x, y, w, h, color=PANEL, ec=MUTED):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.05",
                                facecolor=color, edgecolor=ec, linewidth=1.2))

def arrow(ax, x1, y1, x2, y2, color=BLUE):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=18, linewidth=2, color=color))

# ---------------------------------------------------------------- 1. architecture
fig, ax = plt.subplots(figsize=(10, 6.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.axis("off")
ax.text(0.2, 6.1, "A store with no backend", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 5.7, "Static storefront, JSON catalog, and a private repo that controls access.",
        fontsize=10.5, color=MUTED, va="top")
box(ax, 0.2, 4.15, 3.0, 1.3, color="#12233d", ec=BLUE)
ax.text(1.7, 5.25, "Storefront", fontsize=12.5, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(1.7, 4.85, "HTML / CSS / JavaScript\nstatic web UI", fontsize=10, color=MUTED, ha="center", va="top")
arrow(ax, 3.35, 4.8, 4.15, 4.8)
box(ax, 4.3, 4.15, 3.0, 1.3, color="#241a33", ec=VIOLET)
ax.text(5.8, 5.25, "Catalog (JSON)", fontsize=12.5, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(5.8, 4.85, "Public listing index\n+ listing records", fontsize=10, color=MUTED, ha="center", va="top")
arrow(ax, 7.45, 4.8, 8.25, 4.8)
box(ax, 8.4, 4.15, 1.4, 1.3, color="#1f2a1a", ec=GREEN)
ax.text(9.1, 5.25, "Agent", fontsize=12.5, fontweight="bold", color=TEXT, ha="center", va="top")
ax.text(9.1, 4.85, "discovery\n+ terms", fontsize=10, color=MUTED, ha="center", va="top")
box(ax, 0.2, 2.35, 4.7, 1.45, color="#2a1215", ec=RED)
ax.text(0.45, 3.55, "Access gate — private packages", fontsize=12, fontweight="bold", color=RED, va="top")
ax.text(0.45, 3.18, "muse-ai-app-packages/ holds\nthe private release artifacts.",
        fontsize=10, color=TEXT, va="top")
ax.text(0.45, 2.62, "Access is controlled there.",
        fontsize=10, color=TEXT, va="top")
box(ax, 5.1, 2.35, 4.7, 1.45, color=PANEL, ec=MUTED)
ax.text(5.35, 3.55, "Owner records — private", fontsize=12, fontweight="bold", color=TEXT, va="top")
ax.text(5.35, 3.18, "muse-ai-store-operations/ —\nowner records and queues.",
        fontsize=10, color=TEXT, va="top")
ax.text(5.35, 2.62, "tools/ holds the validators.",
        fontsize=10, color=TEXT, va="top")
ax.text(0.2, 1.85, "Run locally: python3 -m http.server 4173 --directory storefront",
        fontsize=11, color=TEXT, va="top")
ax.text(0.2, 1.45, "then open http://localhost:4173/ — any static server works.",
        fontsize=11, color=MUTED, va="top")
ax.text(0.2, 0.95, "This repository contains no real credentials, private keys, or payment-card data.",
        fontsize=10.5, color=MUTED, va="top")
ax.text(0.2, 0.55, "Store payments are PayPal and Stripe only.",
        fontsize=10.5, color=MUTED, va="top")
ax.text(0.2, 0.15, "Windows and Android are the supported client targets.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/store-architecture.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 2. release rules
fig, ax = plt.subplots(figsize=(10, 5.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.6); ax.axis("off")
ax.text(0.2, 5.3, "Rules at a glance — every release", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 4.9, "From the README. No exceptions, no shortcuts.", fontsize=10.5, color=MUTED, va="top")
rules = [
    ("Muse attribution", "required on every release", GREEN),
    ("Checksum", "required on every release", GREEN),
    ("Signature reference", "required on every release", GREEN),
    ("Review record", "required on every release", GREEN),
    ("Only the owner publishes", "public listings and releases", VIOLET),
    ("Windows + Android", "the supported client targets", BLUE),
    ("PayPal + Stripe only", "store payments — nothing else", AMBER),
    ("Scanner is a filter", "not a guarantee — inspect permissions, verify hashes", RED),
]
y = 4.45
for title, desc, color in rules:
    ax.text(0.2, y, "✓", fontsize=13, fontweight="bold", color=color, va="center")
    ax.text(0.6, y, title, fontsize=12, fontweight="bold", color=TEXT, va="center")
    ax.text(4.35, y, desc, fontsize=11, color=MUTED, va="center")
    y -= 0.5
ax.text(0.2, 0.3, "Support links never grant store access.",
        fontsize=11, color=TEXT)
ax.text(0.2, 0.0, "Users must inspect permissions and verify hashes themselves.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/release-rules.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 3. catalog snapshot
fig, ax = plt.subplots(figsize=(10, 6.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 6.6); ax.axis("off")
ax.text(0.2, 6.35, "The catalog today — 6 listings, all v0.1.0", fontsize=15,
        fontweight="bold", color=TEXT, va="top")
ax.text(0.2, 5.95, "From catalog/index.json. 5 free samples, 1 unverified template.",
        fontsize=10.5, color=MUTED, va="top")
apps = [
    ("Muse Hash", "SHA-256 hash any file or folder from the command line.", "free", GREEN),
    ("Muse Verify", "Verify a Muse signature against the published public key.", "free", GREEN),
    ("Prompt Vault", "Store and retrieve reusable prompts locally, encrypted at rest.", "free", GREEN),
    ("Feed Watcher", "Watch RSS and Atom feeds and hand new entries to Muse.", "free", GREEN),
    ("Muse Catalog Lint", "Validate a Muse listing against the catalog schema.", "free", GREEN),
    ("Example App", "A deliberately small example listing for the catalog template.", "unverified", AMBER),
]
y = 5.5
for name, desc, tier, color in apps:
    box(ax, 0.2, y - 0.58, 9.6, 0.72, color=PANEL, ec=color)
    ax.text(0.45, y - 0.1, name, fontsize=12, fontweight="bold", color=TEXT, va="top")
    ax.text(0.45, y - 0.4, desc, fontsize=10, color=MUTED, va="top")
    ax.text(9.55, y - 0.1, tier, fontsize=11, fontweight="bold", color=color, ha="right", va="top")
    ax.text(9.55, y - 0.4, "v0.1.0", fontsize=10, color=MUTED, ha="right", va="top")
    y -= 0.82
ax.text(0.2, 0.45, "All six run on Windows and Android. Catalog version 2, listing count 6.",
        fontsize=11, color=TEXT)
ax.text(0.2, 0.1, "Sample listings are marked sample in the catalog — verification required where stated.",
        fontsize=9, color=MUTED)
fig.savefig(f"{OUT}/catalog-snapshot.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("wrote:", sorted(os.listdir(OUT)))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
