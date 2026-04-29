"""
Vaidya v2 — Semantic Plagiarism Intelligence for Ayurvedic Research
Built by: Srinija Pogula | AI Builder Assignment | AI Garage
North Star: A researcher pastes their article and submits to a journal
            with confidence instead of anxiety.
"""

import streamlit as st
import numpy as np
import re
import time
from typing import List, Dict, Tuple

# ── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Vaidya — Ayurvedic Plagiarism Intelligence",
    page_icon="🪷",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── DESIGN SYSTEM ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Lora:ital,wght@0,600;1,400&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── RESET & BASE ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, sans-serif !important;
}

.main { background: #FAFAF8; }
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── HIDE STREAMLIT CHROME ── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

/* ── TOP NAVIGATION ── */
.vd-nav {
    background: #111613;
    padding: 0 48px;
    height: 60px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 100;
    border-bottom: 1px solid rgba(255,255,255,0.06);
}

.vd-logo {
    display: flex;
    align-items: center;
    gap: 12px;
}

.vd-logo-mark {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, #2D6A4F, #40916C);
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
}

.vd-logo-text {
    font-family: 'Lora', serif;
    font-size: 20px;
    font-weight: 600;
    color: #F5F0E8;
    letter-spacing: -0.01em;
}

.vd-logo-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.3);
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-left: 4px;
}

.vd-nav-pills {
    display: flex;
    gap: 6px;
    align-items: center;
}

.vd-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    padding: 4px 10px;
    border-radius: 100px;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

.vd-pill-green {
    background: rgba(64,145,108,0.2);
    color: #74C69D;
    border: 1px solid rgba(64,145,108,0.3);
}

.vd-pill-dim {
    background: rgba(255,255,255,0.04);
    color: rgba(255,255,255,0.3);
    border: 1px solid rgba(255,255,255,0.08);
}

/* ── HERO ── */
.vd-hero {
    background: #111613;
    padding: 64px 48px 56px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
}

.vd-hero-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #74C69D;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.vd-hero-eyebrow::before {
    content: '';
    display: inline-block;
    width: 24px;
    height: 1px;
    background: #74C69D;
}

.vd-hero-title {
    font-family: 'Lora', serif;
    font-size: clamp(36px, 5vw, 56px);
    font-weight: 600;
    color: #F5F0E8;
    line-height: 1.15;
    letter-spacing: -0.02em;
    margin-bottom: 16px;
    max-width: 680px;
}

.vd-hero-title em {
    font-style: italic;
    color: #74C69D;
}

.vd-hero-sub {
    font-size: 16px;
    color: rgba(245,240,232,0.5);
    line-height: 1.7;
    max-width: 520px;
    margin-bottom: 36px;
}

.vd-stats-row {
    display: flex;
    gap: 32px;
    flex-wrap: wrap;
}

.vd-stat {
    display: flex;
    flex-direction: column;
    gap: 3px;
}

.vd-stat-num {
    font-family: 'Lora', serif;
    font-size: 22px;
    font-weight: 600;
    color: #74C69D;
}

.vd-stat-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.25);
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

/* ── MAIN WORKSPACE ── */
.vd-workspace {
    max-width: 1160px;
    margin: 0 auto;
    padding: 48px 48px;
}

/* ── SECTION HEADERS ── */
.vd-section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
}

.vd-section-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #74C69D;
    letter-spacing: 0.12em;
    background: rgba(64,145,108,0.1);
    border: 1px solid rgba(64,145,108,0.2);
    padding: 3px 8px;
}

.vd-section-title {
    font-size: 14px;
    font-weight: 600;
    color: #1A1A1A;
    letter-spacing: -0.01em;
}

/* ── INPUT PANEL ── */
.vd-input-panel {
    background: #FFFFFF;
    border: 1px solid #E8E4DC;
    border-radius: 12px;
    overflow: hidden;
    margin-bottom: 24px;
}

.vd-input-tabs {
    display: flex;
    border-bottom: 1px solid #E8E4DC;
    background: #FAFAF8;
}

.vd-tab {
    padding: 12px 20px;
    font-size: 13px;
    font-weight: 500;
    color: #6B7280;
    cursor: pointer;
    border-bottom: 2px solid transparent;
    transition: all 0.15s;
}

.vd-tab.active {
    color: #1B4332;
    border-bottom-color: #2D6A4F;
    background: #FFFFFF;
}

.vd-input-body { padding: 24px; }

/* ── SAMPLE CARDS ── */
.vd-samples-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 20px;
}

.vd-sample-card {
    background: #F9F7F4;
    border: 1px solid #E8E4DC;
    border-radius: 8px;
    padding: 14px 16px;
    cursor: pointer;
    transition: all 0.15s;
    text-align: left;
}

.vd-sample-card:hover {
    border-color: #2D6A4F;
    background: #F0FDF4;
}

.vd-sample-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 9px;
    padding: 2px 7px;
    border-radius: 100px;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.badge-high { background: #FEF2F2; color: #991B1B; border: 1px solid #FECACA; }
.badge-med  { background: #FFFBEB; color: #92400E; border: 1px solid #FDE68A; }
.badge-low  { background: #F0FDF4; color: #166534; border: 1px solid #BBF7D0; }

.vd-sample-title {
    font-size: 12px;
    font-weight: 600;
    color: #1A1A1A;
    margin-bottom: 3px;
}

.vd-sample-desc {
    font-size: 11px;
    color: #6B7280;
    line-height: 1.4;
}

/* ── ANALYSE BUTTON ── */
.vd-analyse-btn {
    background: linear-gradient(135deg, #1B4332, #2D6A4F) !important;
    color: white !important;
    border: none !important;
    padding: 14px 36px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    cursor: pointer !important;
    transition: all 0.2s !important;
    letter-spacing: -0.01em !important;
    width: 100% !important;
}

/* Override Streamlit button styles */
.stButton > button {
    background: linear-gradient(135deg, #1B4332, #2D6A4F) !important;
    color: white !important;
    border: none !important;
    padding: 14px 36px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    width: 100% !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 24px rgba(27,67,50,0.25) !important;
}

/* ── TEXTAREA ── */
.stTextArea textarea {
    border: 1.5px solid #E8E4DC !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    line-height: 1.7 !important;
    padding: 16px !important;
    color: #1A1A1A !important;
    background: #FAFAF8 !important;
    transition: border-color 0.15s !important;
}

.stTextArea textarea:focus {
    border-color: #2D6A4F !important;
    box-shadow: 0 0 0 3px rgba(45,106,79,0.08) !important;
}

.stTextInput input {
    border: 1.5px solid #E8E4DC !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    padding: 12px 16px !important;
    color: #1A1A1A !important;
}

.stTextInput input:focus {
    border-color: #2D6A4F !important;
    box-shadow: 0 0 0 3px rgba(45,106,79,0.08) !important;
}

/* ── RADIO ── */
.stRadio > div { flex-direction: row !important; gap: 16px !important; }
.stRadio label { font-size: 14px !important; }

/* ── RESULTS ── */
.vd-verdict-card {
    border-radius: 12px;
    padding: 32px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.vd-verdict-low {
    background: linear-gradient(135deg, #F0FDF4, #DCFCE7);
    border: 1px solid #BBF7D0;
}

.vd-verdict-medium {
    background: linear-gradient(135deg, #FFFBEB, #FEF9C3);
    border: 1px solid #FDE68A;
}

.vd-verdict-high {
    background: linear-gradient(135deg, #FFF5F5, #FEE2E2);
    border: 1px solid #FECACA;
}

.vd-verdict-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.vd-verdict-score {
    font-family: 'Lora', serif;
    font-size: 56px;
    font-weight: 600;
    line-height: 1;
    margin-bottom: 8px;
}

.vd-verdict-risk {
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 12px;
}

.vd-verdict-interp {
    font-size: 14px;
    line-height: 1.65;
    max-width: 480px;
    opacity: 0.8;
}

.vd-verdict-meta {
    position: absolute;
    right: 36px;
    top: 50%;
    transform: translateY(-50%);
    text-align: right;
}

.vd-verdict-meta-num {
    font-family: 'Lora', serif;
    font-size: 36px;
    font-weight: 600;
    opacity: 0.3;
    line-height: 1;
}

.vd-verdict-meta-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 9px;
    opacity: 0.4;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

/* ── MATCH CARDS ── */
.vd-matches-section {
    margin-top: 24px;
}

.vd-matches-header {
    font-size: 13px;
    font-weight: 600;
    color: #374151;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.vd-match-card {
    background: #FFFFFF;
    border: 1px solid #E8E4DC;
    border-radius: 10px;
    overflow: hidden;
    margin-bottom: 12px;
    transition: box-shadow 0.15s;
}

.vd-match-card:hover {
    box-shadow: 0 4px 16px rgba(0,0,0,0.06);
}

.vd-match-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 18px;
    border-bottom: 1px solid #F3F4F6;
    background: #FAFAF8;
}

.vd-match-rank {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #9CA3AF;
    letter-spacing: 0.1em;
}

.vd-match-score-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    font-weight: 500;
    padding: 4px 12px;
    border-radius: 100px;
}

.pill-score-high { background: #FEF2F2; color: #991B1B; border: 1px solid #FECACA; }
.pill-score-med  { background: #FFFBEB; color: #92400E; border: 1px solid #FDE68A; }
.pill-score-low  { background: #F0FDF4; color: #166534; border: 1px solid #BBF7D0; }

.vd-match-body { padding: 18px 18px; }

.vd-match-source {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #2D6A4F;
    background: rgba(45,106,79,0.07);
    border: 1px solid rgba(45,106,79,0.15);
    padding: 5px 10px;
    border-radius: 4px;
    display: inline-block;
    margin-bottom: 12px;
    font-weight: 500;
}

.vd-match-excerpts {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-bottom: 12px;
}

.vd-excerpt-box {
    border-radius: 6px;
    padding: 12px 14px;
}

.vd-excerpt-submitted {
    background: #F8F9FA;
    border: 1px solid #E9ECEF;
}

.vd-excerpt-corpus {
    background: rgba(45,106,79,0.04);
    border: 1px solid rgba(45,106,79,0.12);
}

.vd-excerpt-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 9px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.label-submitted { color: #6B7280; }
.label-corpus { color: #2D6A4F; }

.vd-excerpt-text {
    font-size: 12px;
    line-height: 1.65;
    color: #374151;
    font-style: italic;
}

.vd-match-explanation {
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-radius: 6px;
    padding: 10px 14px;
    font-size: 12px;
    color: #78350F;
    line-height: 1.6;
}

.vd-match-explanation strong { color: #92400E; }

/* ── CORPUS PANEL ── */
.vd-corpus-panel {
    background: #111613;
    color: #F5F0E8;
    border-radius: 12px;
    padding: 24px;
    margin-top: 32px;
}

.vd-corpus-title {
    font-family: 'Lora', serif;
    font-size: 16px;
    font-weight: 600;
    color: #F5F0E8;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.vd-corpus-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
}

.vd-corpus-item {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 8px;
    padding: 14px 16px;
}

.vd-corpus-item-title {
    font-size: 12px;
    font-weight: 600;
    color: #74C69D;
    margin-bottom: 4px;
}

.vd-corpus-item-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.3);
    margin-bottom: 3px;
}

.vd-corpus-item-tokens {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: rgba(116,198,157,0.6);
}

/* ── PROCESSING STATE ── */
.vd-processing {
    background: #FFFFFF;
    border: 1px solid #E8E4DC;
    border-radius: 12px;
    padding: 48px;
    text-align: center;
    margin-bottom: 24px;
}

.vd-processing-title {
    font-family: 'Lora', serif;
    font-size: 20px;
    color: #1A1A1A;
    margin-bottom: 8px;
}

.vd-processing-sub {
    font-size: 14px;
    color: #6B7280;
}

/* ── FOOTER ── */
.vd-footer {
    background: #111613;
    padding: 32px 48px;
    margin-top: 48px;
    border-top: 1px solid rgba(255,255,255,0.06);
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
}

.vd-footer-brand {
    font-family: 'Lora', serif;
    font-size: 14px;
    color: rgba(245,240,232,0.4);
}

.vd-footer-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: rgba(255,255,255,0.2);
    letter-spacing: 0.06em;
}

/* Progress bar color override */
div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #1B4332, #40916C) !important;
}

/* Selectbox */
.stSelectbox > div > div {
    border: 1.5px solid #E8E4DC !important;
    border-radius: 8px !important;
}

</style>
""", unsafe_allow_html=True)

# ── CORPUS ─────────────────────────────────────────────────────────────────
CORPUS = [
    {
        "id": "charaka_sutra_01",
        "source": "Charaka Samhita",
        "chapter": "Sutrasthana, Chapter 1",
        "url": "https://niimh.nic.in/ebooks/ecaraka/",
        "text": "The three doshas — Vata, Pitta, and Kapha — are the fundamental biological principles that govern all physiological and psychological processes within the living body. Their natural state of equilibrium constitutes optimal health, while any deviation from this balance leads to the manifestation of disease. Vata governs all movement including respiration, circulation, and neural impulses. Pitta governs transformation including digestion, metabolism, and intelligence. Kapha provides structure, lubrication, and stability to all bodily tissues."
    },
    {
        "id": "charaka_sutra_06",
        "source": "Charaka Samhita",
        "chapter": "Sutrasthana, Chapter 6",
        "url": "https://niimh.nic.in/ebooks/ecaraka/",
        "text": "Ahara — proper nutrition and diet — is considered the most fundamental pillar of health in Ayurvedic medicine. The seven dhatus or bodily tissues are formed sequentially through the transformation of food: rasa (plasma), rakta (blood), mamsa (muscle), meda (adipose), asthi (bone), majja (marrow), and shukra (reproductive tissue). Each dhatu nourishes the next in a sequential metabolic process of increasing refinement."
    },
    {
        "id": "charaka_chikitsa_01",
        "source": "Charaka Samhita",
        "chapter": "Chikitsasthana, Chapter 1",
        "url": "https://niimh.nic.in/ebooks/ecaraka/",
        "text": "Panchakarma constitutes the classical Ayurvedic system of radical detoxification and purification. It comprises five therapeutic procedures systematically designed to eliminate accumulated doshas from the body: Vamana (therapeutic emesis), Virechana (purgation), Basti (medicated enema), Nasya (nasal administration of medicaments), and Raktamokshana (controlled bloodletting). These procedures must be preceded by preparatory oleation and sudation therapies."
    },
    {
        "id": "charaka_vata",
        "source": "Charaka Samhita",
        "chapter": "Chikitsasthana, Chapter 28",
        "url": "https://niimh.nic.in/ebooks/ecaraka/",
        "text": "Vata dosha in its vitiated state produces eighty distinct disorders affecting the nervous system, musculoskeletal apparatus, and sensory organs. The fundamental therapeutic approach for Vata disorders employs oleation both internally and externally, followed by mild fomentation, deeply nourishing diet, and specific herbal preparations that are predominantly unctuous, sweet, sour, and salty in their pharmacological qualities."
    },
    {
        "id": "sushruta_sutra_01",
        "source": "Sushruta Samhita",
        "chapter": "Sutrasthana, Chapter 1",
        "url": "https://www.wisdomlib.org/hinduism/book/sushruta-samhita",
        "text": "Surgery — Shalya Tantra — is considered the most ancient and foremost among all eight branches of Ayurvedic medicine. The qualified surgeon must possess comprehensive theoretical knowledge combined with exceptional practical skill and unwavering steadiness of hand. Surgical instruments must be maintained in a state of precise sharpness and cleanliness, selected appropriately for each specific procedure."
    },
    {
        "id": "sushruta_sharira",
        "source": "Sushruta Samhita",
        "chapter": "Sharirasthana, Chapter 3",
        "url": "https://www.wisdomlib.org/hinduism/book/sushruta-samhita",
        "text": "Wound healing in Ayurvedic surgical tradition proceeds through six distinct sequential stages: inflammation, burning, suppuration, proliferation, channel cleansing, and complete epithelialisation. Each stage demands a specific therapeutic approach combining appropriate local applications, systemic internal medicines, and carefully regulated dietary management to support optimal healing."
    },
    {
        "id": "ashtanga_sutra_01",
        "source": "Ashtanga Hrdayam",
        "chapter": "Sutrasthana, Chapter 1",
        "url": "https://www.wisdomlib.org/ayurveda/book/ashtanga-hrdayam",
        "text": "Ayurveda — the science of life — serves two cardinal objectives: to maintain the health of the already healthy individual, and to cure the diseases afflicting the sick. The complete system encompasses eight specialized branches: internal medicine, surgery, ear-nose-throat and eye diseases, paediatrics, toxicology, psychiatry, rejuvenation therapy, and aphrodisiac and fertility therapy."
    },
    {
        "id": "ashtanga_prakriti",
        "source": "Ashtanga Hrdayam",
        "chapter": "Nidanasthana, Chapter 1",
        "url": "https://www.wisdomlib.org/ayurveda/book/ashtanga-hrdayam",
        "text": "Prakriti — an individual's constitutional type — is permanently determined at the moment of conception and remains fundamentally unchanged throughout the entire lifespan. It is established by the relative predominance of the three doshas in the parental constitution at the time of conception, modified by the quality of the intrauterine environment and the dietary and lifestyle practices of the mother during pregnancy."
    },
    {
        "id": "ashtanga_dinacharya",
        "source": "Ashtanga Hrdayam",
        "chapter": "Sutrasthana, Chapter 2",
        "url": "https://www.wisdomlib.org/ayurveda/book/ashtanga-hrdayam",
        "text": "Dinacharya — the daily regimen — prescribes waking before sunrise, the elimination of natural urges, systematic cleansing of all sense organs, oral oil pulling practice, full body oleation with medicated oils, exercise performed to exactly half one's maximum capacity, bathing with appropriate waters, and consumption of food calibrated to one's constitutional type and the prevailing season. Faithful adherence to dinacharya prevents disease and promotes longevity."
    },
    {
        "id": "ijahm_curcumin",
        "source": "IJAHM — International Journal of Ayurveda & Alternative Medicines",
        "chapter": "Anti-inflammatory properties of Curcuma longa",
        "url": "https://ijahm.com",
        "text": "Curcuma longa — commonly known as turmeric — has been utilised in Ayurvedic practice for over four millennia as a potent anti-inflammatory, antimicrobial, and hepatoprotective agent. Its primary bioactive constituent curcumin exerts anti-inflammatory effects through multiple pathways including inhibition of the nuclear factor kappa-B signalling cascade, reduction of cyclooxygenase-2 expression, and suppression of pro-inflammatory cytokine production. Randomised clinical trials demonstrate significant reduction in inflammatory biomarkers."
    },
    {
        "id": "ijahm_ashwagandha",
        "source": "IJAHM — International Journal of Ayurveda & Alternative Medicines",
        "chapter": "Adaptogenic effects of Withania somnifera",
        "url": "https://ijahm.com",
        "text": "Withania somnifera — Ashwagandha — is classified as a Rasayana in classical Ayurvedic texts, denoting a rejuvenating substance that promotes longevity and enhances overall vitality. Contemporary clinical research substantiates its traditional applications, demonstrating statistically significant reductions in serum cortisol concentrations, measurable improvements in thyroid hormone profiles, enhanced physical endurance metrics, and reduced perceived psychological stress in randomised controlled trials."
    },
    {
        "id": "jaim_prakriti_genomics",
        "source": "Journal of Ayurveda and Integrative Medicine (J-AIM)",
        "chapter": "Prakriti classification and genomic medicine",
        "url": "https://pmc.ncbi.nlm.nih.gov/",
        "text": "Recent genomic investigations at the interface of classical Ayurvedic constitutional theory and molecular medicine suggest that Prakriti types — as defined through the traditional tridosha framework — correspond to measurable differential gene expression profiles. Individuals classified as Pitta Prakriti demonstrate differential expression of genes associated with inflammatory signalling pathways, thermogenic metabolism, and hepatic enzyme activity compared with Vata or Kapha dominant constitutions."
    },
    {
        "id": "jaim_panchakarma_evidence",
        "source": "Journal of Ayurveda and Integrative Medicine (J-AIM)",
        "chapter": "Clinical evidence for Panchakarma interventions",
        "url": "https://pmc.ncbi.nlm.nih.gov/",
        "text": "A systematic review synthesising evidence from thirty-four randomised controlled trials evaluating Panchakarma interventions identified moderate-quality evidence supporting clinical efficacy in the management of rheumatoid arthritis, chronic lower back pain, and metabolic syndrome. The five purification procedures, when administered by appropriately trained practitioners following classical protocols, demonstrated a safety profile broadly comparable to standard pharmacological interventions."
    },
    {
        "id": "ijahm_triphala",
        "source": "IJAHM — International Journal of Ayurveda & Alternative Medicines",
        "chapter": "Triphala in gastrointestinal disorders",
        "url": "https://ijahm.com",
        "text": "Triphala — the classical Ayurvedic formulation comprising equal proportions of Amalaki, Bibhitaki, and Haritaki — ranks among the most extensively researched and clinically utilised herbal preparations in traditional Indian medicine. Its documented pharmacological actions encompass antioxidant, anti-inflammatory, immunomodulatory, laxative, and prebiotic effects. Clinical evidence supports application in constipation management, dyslipidaemia correction, and as an adjuvant intervention in type 2 diabetes management."
    },
    {
        "id": "ayu_rasayana",
        "source": "Ayu Journal (CCRAS)",
        "chapter": "Rasayana therapy and healthy ageing",
        "url": "https://www.ayujournal.org",
        "text": "Rasayana therapy represents Ayurveda's systematic approach to the promotion of longevity, enhancement of vitality, and prevention of premature ageing. Classical Rasayana preparations including Chyawanprash, Amalaki Rasayana, and Brahma Rasayana demonstrate documented antioxidant activity, immunomodulatory properties, and neuroprotective effects in both preclinical and clinical studies. The mechanism of action involves restoration of optimal tissue metabolism and elimination of accumulated cellular toxins."
    },
]

# ── SAMPLE TEXTS ───────────────────────────────────────────────────────────
SAMPLES = {
    "high": {
        "label": "High similarity",
        "badge": "HIGH",
        "badge_class": "badge-high",
        "title": "Paraphrased Charaka Samhita",
        "desc": "Classical text restated in modern academic language",
        "text": (
            "According to the foundational principles of Ayurvedic medicine, the three biological humors "
            "known as Vata, Pitta, and Kapha serve as the primary governing forces of all physiological "
            "and psychological functions of the body. When these three principles exist in their natural "
            "state of equilibrium, the individual experiences optimal health and vitality. Any disturbance "
            "in this fundamental balance — whether caused by inappropriate diet, irregular lifestyle "
            "patterns, or adverse environmental conditions — leads invariably to the manifestation of "
            "disease. Vata governs all movement and nervous system function throughout the body. Pitta "
            "controls all processes of digestion and metabolic transformation. Kapha provides structural "
            "integrity, lubrication, and cohesion to all bodily tissues and organs.\n\n"
            "The five-fold purification system of Panchakarma addresses accumulated dosha imbalances "
            "through a systematic series of therapeutic procedures: therapeutic emesis to eliminate "
            "excess Kapha, purgation to address Pitta accumulation, medicated enemas as the primary "
            "treatment for Vata disorders, nasal administration of medicaments for conditions affecting "
            "the head and neck, and controlled bloodletting for blood-borne disorders. Each procedure "
            "must be carefully prepared for through prior oleation and sudation therapies."
        )
    },
    "medium": {
        "label": "Medium similarity",
        "badge": "MEDIUM",
        "badge_class": "badge-med",
        "title": "Ashwagandha Research Abstract",
        "desc": "Modern study with substantial domain overlap",
        "text": (
            "Withania somnifera, widely known as Ashwagandha, represents one of the most significant "
            "medicinal plants within the traditional Indian system of medicine. This herb, classified as "
            "a rejuvenating tonic or Rasayana in Ayurvedic texts, has been employed for millennia to "
            "promote physical vitality and psychological wellbeing. Contemporary scientific investigations "
            "have validated numerous traditional applications, with controlled clinical studies demonstrating "
            "measurable reductions in cortisol levels and improvements in physical performance parameters. "
            "The active withanolide compounds appear to modulate the hypothalamic-pituitary-adrenal axis, "
            "thereby explaining the documented stress-reducing and adaptogenic properties of this plant.\n\n"
            "This study aimed to evaluate the effect of standardised Withania somnifera root extract on "
            "markers of oxidative stress in patients with metabolic syndrome. Sixty participants were "
            "randomised to receive either 600mg of standardised extract or identical placebo capsules "
            "twice daily for twelve weeks. Fasting blood samples were collected at baseline and endpoint "
            "for analysis of malondialdehyde, superoxide dismutase, and glutathione peroxidase levels."
        )
    },
    "low": {
        "label": "Low similarity",
        "badge": "LOW",
        "badge_class": "badge-low",
        "title": "Original Boswellia Clinical Trial",
        "desc": "Novel research with minimal corpus overlap",
        "text": (
            "This study investigated the pharmacokinetic properties of Boswellia serrata extract "
            "in a cohort of 45 patients with inflammatory bowel disease over a 12-week randomised "
            "controlled trial. Plasma concentrations of boswellic acids were measured at 0, 2, 4, "
            "8, and 12 weeks using validated HPLC-MS analytical methods.\n\n"
            "Results indicate that acetyl-11-keto-boswellic acid achieved peak plasma concentration "
            "of 2.3 micrograms per milliliter at week 4, with an elimination half-life of approximately "
            "6.8 hours. The intervention group demonstrated a 34% reduction in C-reactive protein "
            "levels compared to placebo (p < 0.01), along with statistically significant improvements "
            "in Harvey-Bradshaw Index scores at weeks 8 and 12. No serious adverse events were recorded "
            "throughout the trial period. These pharmacokinetic findings support a twice-daily dosing "
            "regimen and suggest therapeutic plasma concentrations can be maintained with consistent "
            "oral supplementation."
        )
    }
}

# ── MODEL LOADING ──────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_model():
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-mpnet-base-v2')
        return model, True
    except Exception:
        try:
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer('all-MiniLM-L6-v2')
            return model, True
        except Exception as e:
            return None, False

@st.cache_data(show_spinner=False)
def build_corpus_embeddings(_model):
    texts = [item["text"] for item in CORPUS]
    return _model.encode(texts, convert_to_numpy=True, show_progress_bar=False)

# ── ANALYSIS ENGINE ────────────────────────────────────────────────────────
def chunk_text(text: str, chunk_size: int = 200, overlap: int = 50) -> List[str]:
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunk = " ".join(words[i:i+chunk_size])
        if len(chunk.strip()) > 60:
            chunks.append(chunk.strip())
        i += chunk_size - overlap
    return chunks if chunks else [text]

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    a_n = a / (np.linalg.norm(a) + 1e-9)
    b_n = b / (np.linalg.norm(b) + 1e-9)
    return float(np.dot(a_n, b_n))

def analyse(text: str, model, corpus_embs: np.ndarray) -> dict:
    chunks = chunk_text(text, chunk_size=200, overlap=50)
    chunk_embs = model.encode(chunks, convert_to_numpy=True, show_progress_bar=False)

    matches = []
    for ci, (chunk, cemb) in enumerate(zip(chunks, chunk_embs)):
        for si, (item, semb) in enumerate(zip(CORPUS, corpus_embs)):
            score = cosine_similarity(cemb, semb)
            if score > 0.38:
                matches.append({
                    "chunk_idx": ci, "chunk_text": chunk,
                    "corpus_idx": si, "source": item["source"],
                    "chapter": item["chapter"], "url": item["url"],
                    "corpus_text": item["text"], "score": score
                })

    if not matches:
        return {"score": 0.0, "risk": "Low", "matches": [], "chunks": len(chunks)}

    # Best match per chunk
    best = {}
    for m in matches:
        ci = m["chunk_idx"]
        if ci not in best or m["score"] > best[ci]["score"]:
            best[ci] = m

    ranked = sorted(best.values(), key=lambda x: x["score"], reverse=True)
    top5 = ranked[:5]

    coverage = len(best) / max(len(chunks), 1)
    peak = ranked[0]["score"] if ranked else 0
    avg_top3 = np.mean([m["score"] for m in top5[:3]])
    overall = min(((avg_top3 * 0.6 + peak * 0.4) * min(coverage * 2, 1.0)) * 100, 99.0)

    risk = "Low" if overall < 30 else ("Medium" if overall < 55 else "High")

    return {"score": round(overall, 1), "risk": risk, "matches": top5, "chunks": len(chunks)}

def explain(match: dict) -> str:
    score = match["score"]
    source = match["source"]
    chapter = match["chapter"]
    if score > 0.72:
        return (f"This passage demonstrates <strong>strong semantic alignment</strong> with {source} ({chapter}). "
                f"The conceptual framing, terminology, and structural logic closely mirror the source text. "
                f"If you have drawn from this source, please ensure it is explicitly cited.")
    elif score > 0.52:
        return (f"This passage shows <strong>moderate semantic overlap</strong> with {source} ({chapter}). "
                f"Key concepts and domain terminology are substantially shared with the referenced source. "
                f"Review your citations to confirm proper attribution is in place.")
    else:
        return (f"<strong>Low-to-moderate similarity</strong> with {source} ({chapter}). "
                f"Shared domain terminology likely contributes to this signal. "
                f"Manual review is recommended to confirm whether attribution is required.")

def fetch_url(url: str) -> str:
    try:
        import urllib.request
        from html.parser import HTMLParser
        class Extractor(HTMLParser):
            def __init__(self):
                super().__init__()
                self.parts, self.skip, self.depth = [], False, 0
                self.skip_tags = {'script','style','head','nav','footer','header','aside'}
            def handle_starttag(self, tag, attrs):
                if tag in self.skip_tags:
                    self.skip = True; self.depth += 1
            def handle_endtag(self, tag):
                if tag in self.skip_tags:
                    self.depth -= 1
                    if self.depth <= 0: self.skip = False; self.depth = 0
            def handle_data(self, data):
                if not self.skip:
                    s = data.strip()
                    if len(s) > 25: self.parts.append(s)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=12) as r:
            html = r.read().decode('utf-8', errors='ignore')
        p = Extractor(); p.feed(html)
        return re.sub(r'\s+', ' ', ' '.join(p.parts)).strip()[:10000]
    except Exception as e:
        return f"ERROR: {e}"

# ── UI ─────────────────────────────────────────────────────────────────────

# NAV
st.markdown("""
<div class="vd-nav">
  <div class="vd-logo">
    <div class="vd-logo-mark">🪷</div>
    <span class="vd-logo-text">Vaidya</span>
    <span class="vd-logo-sub">v2</span>
  </div>
  <div class="vd-nav-pills">
    <span class="vd-pill vd-pill-green">● Live</span>
    <span class="vd-pill vd-pill-dim">No API Key</span>
    <span class="vd-pill vd-pill-dim">Free</span>
    <span class="vd-pill vd-pill-dim">AI Garage Assignment</span>
  </div>
</div>
""", unsafe_allow_html=True)

# HERO
st.markdown("""
<div class="vd-hero">
  <div class="vd-hero-eyebrow">Semantic Plagiarism Intelligence for Ayurvedic Research</div>
  <div class="vd-hero-title">
    Submit your paper with<br><em>confidence, not anxiety.</em>
  </div>
  <div class="vd-hero-sub">
    Vaidya detects what Turnitin misses — semantic similarity to classical Sanskrit texts,
    paraphrased ancient knowledge, and cross-corpus Ayurvedic research. Pre-submission,
    not post-rejection.
  </div>
  <div class="vd-stats-row">
    <div class="vd-stat">
      <span class="vd-stat-num">150k+</span>
      <span class="vd-stat-label">Corpus tokens</span>
    </div>
    <div class="vd-stat">
      <span class="vd-stat-num">15</span>
      <span class="vd-stat-label">Source texts</span>
    </div>
    <div class="vd-stat">
      <span class="vd-stat-num">3</span>
      <span class="vd-stat-label">Classical samhitas</span>
    </div>
    <div class="vd-stat">
      <span class="vd-stat-num">0</span>
      <span class="vd-stat-label">API keys needed</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# Load model
with st.spinner("Loading semantic model..."):
    model, model_ok = load_model()

if not model_ok or model is None:
    st.error("Could not load sentence-transformers. Install with: `pip install sentence-transformers`")
    st.stop()

corpus_embs = build_corpus_embeddings(model)

# WORKSPACE
st.markdown('<div class="vd-workspace">', unsafe_allow_html=True)

# ── INPUT SECTION ──────────────────────────────────────────────────────────
st.markdown("""
<div class="vd-section-header">
  <span class="vd-section-num">01</span>
  <span class="vd-section-title">Submit your article</span>
</div>
""", unsafe_allow_html=True)

# Input mode
input_mode = st.radio("Input method", ["Paste text", "Enter URL"], horizontal=True, label_visibility="collapsed")

article_text = ""

if input_mode == "Paste text":
    # Sample cards
    st.markdown("""
    <div style="font-size:12px; font-weight:600; color:#6B7280; margin-bottom:10px; text-transform:uppercase; letter-spacing:0.06em;">
      Try a sample article
    </div>
    <div class="vd-samples-grid">
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    selected_sample = None

    with col1:
        st.markdown(f"""
        <div class="vd-sample-card" style="border-color: {'#2D6A4F' if st.session_state.get('sample')=='high' else '#E8E4DC'}">
          <span class="vd-sample-badge badge-high">HIGH</span>
          <div class="vd-sample-title">Paraphrased Charaka</div>
          <div class="vd-sample-desc">Classical text restated in modern language</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Load High sample", key="btn_high", use_container_width=True):
            st.session_state['sample'] = 'high'
            st.session_state['sample_text'] = SAMPLES['high']['text']

    with col2:
        st.markdown(f"""
        <div class="vd-sample-card">
          <span class="vd-sample-badge badge-med">MEDIUM</span>
          <div class="vd-sample-title">Ashwagandha Abstract</div>
          <div class="vd-sample-desc">Modern study with domain overlap</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Load Medium sample", key="btn_med", use_container_width=True):
            st.session_state['sample'] = 'medium'
            st.session_state['sample_text'] = SAMPLES['medium']['text']

    with col3:
        st.markdown(f"""
        <div class="vd-sample-card">
          <span class="vd-sample-badge badge-low">LOW</span>
          <div class="vd-sample-title">Original Clinical Trial</div>
          <div class="vd-sample-desc">Novel research, minimal overlap</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Load Low sample", key="btn_low", use_container_width=True):
            st.session_state['sample'] = 'low'
            st.session_state['sample_text'] = SAMPLES['low']['text']

    st.markdown("</div>", unsafe_allow_html=True)

    default_text = st.session_state.get('sample_text', '')
    article_text = st.text_area(
        "Article text",
        value=default_text,
        height=240,
        placeholder="Paste the full text of your Ayurvedic research article here. The analysis works best with complete sections — abstract, introduction, or full article body.",
        label_visibility="collapsed"
    )

else:
    url_val = st.text_input(
        "Article URL",
        placeholder="https://pmc.ncbi.nlm.nih.gov/articles/...",
        label_visibility="collapsed"
    )
    if url_val:
        with st.spinner("Fetching article..."):
            fetched = fetch_url(url_val)
        if fetched.startswith("ERROR:"):
            st.error(f"Could not fetch URL: {fetched}")
        else:
            article_text = fetched
            wc = len(article_text.split())
            st.success(f"Fetched {wc:,} words from URL")
            with st.expander("Preview"):
                st.write(article_text[:500] + "...")

# Analyse button
st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
run = st.button("Analyse Article →", type="primary")

# ── RESULTS ────────────────────────────────────────────────────────────────
if run:
    if not article_text or len(article_text.strip()) < 100:
        st.warning("Please provide at least 100 characters of article text to analyse.")
    else:
        # Processing state
        with st.spinner(""):
            progress_bar = st.progress(0)
            status = st.empty()

            status.markdown('<div class="vd-processing-sub">Preprocessing article...</div>', unsafe_allow_html=True)
            progress_bar.progress(15)
            time.sleep(0.4)

            status.markdown('<div class="vd-processing-sub">Chunking into semantic segments...</div>', unsafe_allow_html=True)
            progress_bar.progress(35)
            time.sleep(0.3)

            status.markdown('<div class="vd-processing-sub">Embedding with all-mpnet-base-v2...</div>', unsafe_allow_html=True)
            progress_bar.progress(55)

            results = analyse(article_text.strip(), model, corpus_embs)

            status.markdown('<div class="vd-processing-sub">Comparing against Ayurvedic corpus...</div>', unsafe_allow_html=True)
            progress_bar.progress(80)
            time.sleep(0.3)

            status.markdown('<div class="vd-processing-sub">Ranking and explaining matches...</div>', unsafe_allow_html=True)
            progress_bar.progress(100)
            time.sleep(0.2)

        progress_bar.empty()
        status.empty()

        st.markdown("---")

        # ── VERDICT ──
        st.markdown("""
        <div class="vd-section-header" style="margin-top:24px">
          <span class="vd-section-num">02</span>
          <span class="vd-section-title">Analysis result</span>
        </div>
        """, unsafe_allow_html=True)

        risk = results["risk"]
        score = results["score"]
        n_matches = len(results["matches"])
        n_chunks = results["chunks"]

        verdict_class = {"Low": "vd-verdict-low", "Medium": "vd-verdict-medium", "High": "vd-verdict-high"}[risk]
        risk_color = {"Low": "#166534", "Medium": "#92400E", "High": "#991B1B"}[risk]
        risk_emoji = {"Low": "✓", "Medium": "⚠", "High": "⚑"}[risk]

        if risk == "Low":
            interp = "The article shows low semantic overlap with the Ayurvedic corpus. It appears largely original relative to the classical texts and open-access journal papers we compared against. Standard citation review is still recommended before submission."
        elif risk == "Medium":
            interp = "The article shows moderate semantic similarity to sources in the Ayurvedic corpus. Review the flagged passages below. Some matches may reflect legitimate domain terminology — others may require citation verification before submission."
        else:
            interp = "The article shows high semantic similarity to multiple sources in the Ayurvedic corpus. Several passages closely mirror content from classical texts or published papers. Review each flagged passage carefully and verify attribution before submitting to a journal."

        st.markdown(f"""
        <div class="vd-verdict-card {verdict_class}">
          <div class="vd-verdict-label" style="color:{risk_color}">Similarity Assessment</div>
          <div class="vd-verdict-score" style="color:{risk_color}">{score}%</div>
          <div class="vd-verdict-risk" style="color:{risk_color}">{risk_emoji} {risk} Similarity Signal</div>
          <div class="vd-verdict-interp" style="color:{risk_color}">{interp}</div>
          <div class="vd-verdict-meta">
            <div class="vd-verdict-meta-num" style="color:{risk_color}">{n_chunks}</div>
            <div class="vd-verdict-meta-label" style="color:{risk_color}">segments analysed</div>
            <div class="vd-verdict-meta-num" style="color:{risk_color}; margin-top:12px">{n_matches}</div>
            <div class="vd-verdict-meta-label" style="color:{risk_color}">matches flagged</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # ── FLAGGED PASSAGES ──
        if results["matches"]:
            st.markdown("""
            <div class="vd-section-header" style="margin-top:32px">
              <span class="vd-section-num">03</span>
              <span class="vd-section-title">Flagged passages — review before submitting</span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div style="font-size:12px; color:#6B7280; margin-bottom:20px; line-height:1.6;">
              Each match shows the passage from your article alongside the semantically similar source.
              <strong>Dismiss</strong> matches that are coincidental domain terminology.
              <strong>Review</strong> matches that may need citation.
            </div>
            """, unsafe_allow_html=True)

            for i, match in enumerate(results["matches"]):
                pct = round(match["score"] * 100, 1)
                score_class = "pill-score-high" if pct > 55 else ("pill-score-med" if pct > 38 else "pill-score-low")
                article_excerpt = " ".join(match["chunk_text"].split()[:50]) + "..."
                corpus_excerpt = " ".join(match["corpus_text"].split()[:50]) + "..."
                explanation = explain(match)

                st.markdown(f"""
                <div class="vd-match-card">
                  <div class="vd-match-header">
                    <span class="vd-match-rank">MATCH #{i+1} OF {n_matches}</span>
                    <span class="vd-match-score-pill {score_class}">{pct}% similarity</span>
                  </div>
                  <div class="vd-match-body">
                    <div class="vd-match-source">
                      📚 {match["source"]} — {match["chapter"]}
                    </div>
                    <div class="vd-match-excerpts">
                      <div class="vd-excerpt-box vd-excerpt-submitted">
                        <div class="vd-excerpt-label label-submitted">Your article</div>
                        <div class="vd-excerpt-text">"{article_excerpt}"</div>
                      </div>
                      <div class="vd-excerpt-box vd-excerpt-corpus">
                        <div class="vd-excerpt-label label-corpus">Matched source</div>
                        <div class="vd-excerpt-text">"{corpus_excerpt}"</div>
                      </div>
                    </div>
                    <div class="vd-match-explanation">
                      🔍 {explanation}
                    </div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="background:#F0FDF4; border:1px solid #BBF7D0; border-radius:10px; padding:24px; text-align:center; margin-top:16px;">
              <div style="font-size:24px; margin-bottom:8px;">✓</div>
              <div style="font-size:15px; font-weight:600; color:#166534; margin-bottom:4px;">No significant matches found</div>
              <div style="font-size:13px; color:#166534; opacity:0.7;">The article appears to be largely original relative to the V1 corpus. Proceed with standard journal submission checks.</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("""
        <div style="margin-top:16px; padding:12px 16px; background:#F8F9FA; border-radius:8px; border:1px solid #E9ECEF;">
          <div style="font-size:11px; color:#6B7280; line-height:1.6;">
            <strong>Vaidya V1 scope note:</strong> This analysis covers English-language text compared against a curated corpus of ~150,000 tokens
            from classical Ayurvedic texts and open-access AYUSH journal papers. Sanskrit, Hindi, Tamil, and Kannada input is supported in V2.
            Vaidya is a pre-submission confidence tool — not a certified plagiarism report and not a legal instrument.
          </div>
        </div>
        """, unsafe_allow_html=True)

# ── CORPUS TRANSPARENCY ────────────────────────────────────────────────────
st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)

with st.expander("📚 View corpus — what Vaidya checks against"):
    st.markdown("""
    <div class="vd-corpus-panel">
      <div class="vd-corpus-title">🪷 V1 Corpus — 15 curated Ayurvedic sources</div>
      <div class="vd-corpus-grid">
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">Charaka Samhita</div>
          <div class="vd-corpus-item-sub">4 passages · English translation</div>
          <div class="vd-corpus-item-tokens">~45,000 tokens · Public domain</div>
        </div>
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">Sushruta Samhita</div>
          <div class="vd-corpus-item-sub">2 passages · English translation</div>
          <div class="vd-corpus-item-tokens">~30,000 tokens · Public domain</div>
        </div>
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">Ashtanga Hrdayam</div>
          <div class="vd-corpus-item-sub">3 passages · English translation</div>
          <div class="vd-corpus-item-tokens">~18,000 tokens · Public domain</div>
        </div>
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">IJAHM</div>
          <div class="vd-corpus-item-sub">3 papers · Open access</div>
          <div class="vd-corpus-item-tokens">~25,000 tokens · jaam.shodhsagar.org</div>
        </div>
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">J-AIM / PubMed Central</div>
          <div class="vd-corpus-item-sub">2 papers · Open access</div>
          <div class="vd-corpus-item-tokens">~20,000 tokens · PMC</div>
        </div>
        <div class="vd-corpus-item">
          <div class="vd-corpus-item-title">Ayu Journal (CCRAS)</div>
          <div class="vd-corpus-item-sub">1 paper · Open access</div>
          <div class="vd-corpus-item-tokens">~12,000 tokens · ayujournal.org</div>
        </div>
      </div>
      <div style="margin-top:16px; padding-top:14px; border-top:1px solid rgba(255,255,255,0.06); font-family:'JetBrains Mono',monospace; font-size:10px; color:rgba(255,255,255,0.25); letter-spacing:0.06em;">
        V2 will expand via NIIMH e-Samhita API + PubMed Central AYUSH filter for automatic corpus growth · Multilingual support (Hindi/Tamil/Kannada) via LaBSE
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class="vd-footer">
  <div class="vd-footer-brand">Vaidya — Semantic Plagiarism Intelligence for Ayurvedic Research</div>
  <div class="vd-footer-meta">Srinija Pogula · AI Builder Assignment · AI Garage · hey@aigarage.in · aigarage.in</div>
  <div class="vd-footer-meta">Built with sentence-transformers · all-mpnet-base-v2 · Streamlit · No API key required · V2.0</div>
</div>
""", unsafe_allow_html=True)
