#!/usr/bin/env python3
"""
Simha Bullion Multi-Page Website Generator
Strictly mirrors the visual design, color tokens, and editorial aesthetic of Simha Refinery.
Palette: Pristine Light Canvas (#FFFFFF / #FBFBFC), Sovereign Navy (#0C1E36 / #071324), Prestige Gold (#FBBA03)
Typography: Cormorant Garamond + Plus Jakarta Sans + IBM Plex Mono
"""

import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

def get_head(title, description, canonical_page=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Simha Bullion Dubai</title>
  <meta name="description" content="{description}">
  <meta name="author" content="Simha Bullion">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="https://simhabullion.com/{canonical_page}">
  
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://simhabullion.com/{canonical_page}">
  <meta property="og:title" content="{title} | Simha Bullion Dubai">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://simhabullion.com/assets/img/brand/simha_primary-vertical_color.svg">
  <meta name="theme-color" content="#0C1E36">

  <!-- Favicons -->
  <link rel="icon" type="image/svg+xml" href="assets/img/brand/favicon.svg">
  <link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">

  <!-- Stylesheet -->
  <link rel="stylesheet" href="assets/css/simha-bullion.css">

  <!-- JSON-LD Structured Data -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FinancialService",
    "name": "Simha Bullion",
    "url": "https://simhabullion.com/",
    "logo": "https://simhabullion.com/assets/img/brand/simha_horizontal_color.svg",
    "description": "Institutional physical precious metals trading house in Dubai. Direct market execution for 999.9 investment gold kilobars, TT bars, minted bars, and segregated vault custody.",
    "address": {{
      "@type": "PostalAddress",
      "streetAddress": "Meydan Grandstand, 6th Floor, Meydan Road, Nad Al Sheba",
      "addressLocality": "Dubai",
      "addressCountry": "AE"
    }},
    "telephone": "+971585689509",
    "email": "contact@simhabullion.com"
  }}
  </script>
</head>
<body>
"""

def get_top_ticker():
    return """  <!-- TOP LIVE BULLION TICKER STRIP (Simha Refinery Exact Style) -->
  <div class="ticker-bar">
    <div class="container-wide ticker-desktop">
      <div class="ticker-stream" id="metalsTicker">
        <div class="ticker-item">
          <span class="live-pulse-dot"></span>
          <span class="metal-name">SPOT GOLD (XAU/USD):</span>
          <span class="metal-price" id="p-xau">$3,382.40</span>
          <span class="metal-change up">+0.64%</span>
        </div>
        <div class="ticker-item">
          <span class="metal-name">DUBAI 24K (AED/G):</span>
          <span class="metal-price" id="p-aed24">399.35 AED</span>
          <span class="metal-change up">Spot Parity</span>
        </div>
        <div class="ticker-item">
          <span class="metal-name">DUBAI 22K (AED/G):</span>
          <span class="metal-price" id="p-aed22">365.80 AED</span>
          <span class="metal-change up">Spot Parity</span>
        </div>
        <div class="ticker-item">
          <span class="metal-name">TEN TOLA BAR (116.64G):</span>
          <span class="metal-price" id="p-tt">46,540 AED</span>
          <span class="metal-change up">Continuous Liquid</span>
        </div>
        <div class="ticker-item">
          <span class="metal-name">1KG CAST BAR 999.9:</span>
          <span class="metal-price" id="p-kilo-tick">399,500 AED</span>
          <span class="metal-change up">Institutional Ask</span>
        </div>
      </div>

      <div style="display:flex;align-items:center;gap:12px;flex-shrink:0;">
        <div class="currency-switcher">
          <span>CURRENCY:</span>
          <select id="currSelect" aria-label="Base Currency Selector">
            <option value="AED" selected>AED (د.إ)</option>
            <option value="USD">USD ($)</option>
            <option value="EUR">EUR (€)</option>
            <option value="GBP">GBP (£)</option>
          </select>
        </div>
      </div>
    </div>
  </div>
"""

def get_header(active_nav="home"):
    company_active = active_nav in ("about", "team", "compliance")
    
    return f"""  <!-- PRISTINE STICKY NAVBAR (Simha Refinery Exact Style) -->
  <header class="navbar">
    <div class="container-wide" style="display:flex;align-items:center;justify-content:space-between;width:100%;gap:1rem;">
      
      <!-- Brand Lockup with Official Simha Refinery Standard Vector Logo -->
      <a href="index.html" class="brand-lockup" aria-label="Simha Bullion Home">
        <img src="assets/img/brand/simha_horizontal_color.svg" alt="SIMHA" class="brand-logo-img">
      </a>

      <!-- Desktop Streamlined Navigation -->
      <nav class="nav-links" id="mainNav">
        <a href="index.html" class="nav-link{' active' if active_nav == 'home' else ''}">Home</a>
        <a href="live-rates.html" class="nav-link{' active' if active_nav == 'rates' else ''}">Live Rates</a>
        <a href="products.html" class="nav-link{' active' if active_nav == 'products' else ''}">Physical Bullion</a>
        <a href="trading-desk.html" class="nav-link{' active' if active_nav == 'trading' else ''}">Trading Desk</a>
        <a href="vault-custody.html" class="nav-link{' active' if active_nav == 'vault' else ''}">Vault Custody</a>
        
        <div class="nav-dropdown">
          <a href="about.html" class="nav-link{' active' if company_active else ''}">
            <span>Company</span>
            <svg class="dropdown-chevron" width="10" height="6" viewBox="0 0 10 6" fill="none"><path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
          </a>
          <div class="dropdown-menu">
            <a href="about.html" class="dropdown-item{' active' if active_nav == 'about' else ''}">About Simha Bullion</a>
            <a href="team.html" class="dropdown-item{' active' if active_nav == 'team' else ''}">Board of Directors</a>
            <a href="compliance.html" class="dropdown-item{' active' if active_nav == 'compliance' else ''}">Zero VAT &amp; Compliance</a>
          </div>
        </div>

        <a href="contact.html" class="nav-link{' active' if active_nav == 'contact' else ''}">Contact</a>
      </nav>

      <!-- Action Elements -->
      <div style="display:flex;align-items:center;gap:0.75rem;flex-shrink:0;">
        <a href="contact.html" class="btn btn-primary btn-sm">
          <span>Trade Desk</span>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
        </a>
        <button class="mobile-toggle" id="menuToggle" aria-label="Toggle Navigation">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
      </div>

    </div>
  </header>
"""

def get_footer():
    return """  <!-- CORPORATE FOOTER WITH INFINITE MARQUEE TAPE (Simha Refinery Exact Style) -->
  <footer class="footer">
    
    <!-- Institutional Hallmarks Marquee Strip -->
    <div class="footer-hallmarks">
      <div class="footer-hallmarks-marquee">
        <div class="footer-hallmarks-track">
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">999.9 FINE GOLD</span><span class="footer-hallmark-desc">Investment Kilobars</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">TEN TOLA 999.0</span><span class="footer-hallmark-desc">Dubai Classic Benchmark</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">ZERO UAE VAT</span><span class="footer-hallmark-desc">Federal Decree-Law No. 8</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">DUBAI DEPOSITORY</span><span class="footer-hallmark-desc">Segregated Allocated Custody</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">100% INSURED</span><span class="footer-hallmark-desc">Lloyd's Underwritten</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">TRANSGUARD &amp; BRINK'S</span><span class="footer-hallmark-desc">Armored Secure Logistics</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">OECD COMPLIANT</span><span class="footer-hallmark-desc">Responsible Mineral Sourcing</span></div>
        </div>
        <div class="footer-hallmarks-track" aria-hidden="true">
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">999.9 FINE GOLD</span><span class="footer-hallmark-desc">Investment Kilobars</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">TEN TOLA 999.0</span><span class="footer-hallmark-desc">Dubai Classic Benchmark</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">ZERO UAE VAT</span><span class="footer-hallmark-desc">Federal Decree-Law No. 8</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">DUBAI DEPOSITORY</span><span class="footer-hallmark-desc">Segregated Allocated Custody</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">100% INSURED</span><span class="footer-hallmark-desc">Lloyd's Underwritten</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">TRANSGUARD &amp; BRINK'S</span><span class="footer-hallmark-desc">Armored Secure Logistics</span></div>
          <div class="footer-hallmark-divider"></div>
          <div class="footer-hallmark-item"><span class="footer-hallmark-code">OECD COMPLIANT</span><span class="footer-hallmark-desc">Responsible Mineral Sourcing</span></div>
        </div>
      </div>
    </div>

    <!-- Main Footer Grid -->
    <div class="container footer-main">
      <div class="footer-grid">
        <div>
          <a href="index.html" class="brand-lockup brand-lockup-footer" style="margin-bottom:1.5rem;text-decoration:none;display:inline-block;">
            <img src="assets/img/brand/simha_horizontal_dark.svg" alt="SIMHA" class="brand-logo-img-footer">
          </a>
          <p style="color:#94A3B8;font-size:0.9rem;line-height:1.7;max-width:340px;margin-bottom:1.5rem;">
            Simha Bullion is Dubai's sovereign gateway for institutional physical precious metals dealing, two-way spot liquidity, and allocated secure vault custody.
          </p>
          <div style="display:flex;gap:10px;align-items:center;">
            <span class="purity-pill" style="background:rgba(255,255,255,0.08);border-color:rgba(255,255,255,0.15);color:#F8FAFC;">UAE Good Delivery Standard</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
        </div>

        <div>
          <div class="footer-col-title">Bullion Products</div>
          <div class="footer-links-list">
            <a href="products.html">1kg Investment Cast Bars 999.9</a>
            <a href="products.html">Ten Tola Bars (TT Bars 999.0)</a>
            <a href="products.html">Minted CertiPack 100g</a>
            <a href="products.html">Minted CertiPack 50g</a>
            <a href="products.html">Simha Sovereign 1oz Gold Coins</a>
            <a href="products.html">Kilobar 995 Casting Standard</a>
          </div>
        </div>

        <div>
          <div class="footer-col-title">Services &amp; Vaulting</div>
          <div class="footer-links-list">
            <a href="live-rates.html">Real-Time Spot Rate Terminal</a>
            <a href="trading-desk.html">Two-Way Physical Liquidity</a>
            <a href="trading-desk.html">Wholesale Jeweler Consignment</a>
            <a href="vault-custody.html">Allocated Dubai Vault Custody</a>
            <a href="vault-custody.html">Brink's &amp; Transguard Logistics</a>
            <a href="trading-desk.html">Scrap Gold &amp; Doré Buyback Desk</a>
          </div>
        </div>

        <div>
          <div class="footer-col-title">Corporate &amp; Contact</div>
          <div class="footer-links-list">
            <a href="team.html">Board of Directors &amp; Governance</a>
            <a href="about.html">Simha Precious Metals Ecosystem</a>
            <a href="compliance.html">AML/CFT Policy &amp; goAML</a>
            <a href="compliance.html">Federal Decree-Law No. 8 (Zero VAT)</a>
            <a href="contact.html">Deira Gold Souq VIP Suite</a>
            <a href="contact.html">Meydan Grandstand Head Office</a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div>&copy; 2026 Simha Bullion. All rights reserved. Commercial License under Dubai Department of Economy and Tourism (DET).</div>
        <div style="display:flex;gap:20px;">
          <a href="compliance.html">Regulatory Disclosures</a>
          <a href="compliance.html">Terms of Dealing</a>
          <a href="compliance.html">Privacy &amp; AML Policy</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- PRICE LOCK GUARANTEE MODAL -->
  <div class="modal-backdrop" id="priceLockModal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="modal-dialog">
      <button class="modal-close-btn" id="modalCloseBtn" aria-label="Close modal">&times;</button>
      
      <div style="text-align:center;margin-bottom:1.5rem;">
        <span class="eyebrow" style="color:#B45309;">INSTITUTIONAL PRICE LOCK SESSION</span>
        <h3 id="modalTitle" style="color:var(--corp-navy-primary);font-size:1.8rem;margin:0.25rem 0 0.5rem;">Lock Spot Execution Rate</h3>
        <p style="font-size:0.88rem;color:var(--corp-text-secondary);">
          Live spot price frozen for physical allocation &amp; trade voucher issuance.
        </p>
      </div>

      <div style="background:var(--corp-canvas-elevated);border:1px solid var(--corp-border);border-radius:var(--radius-sm);padding:1.25rem;margin-bottom:1.5rem;">
        <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;font-size:0.88rem;">
          <span style="color:var(--corp-text-muted);">Allocated Product:</span>
          <strong id="modalProdTitle" style="color:var(--corp-navy-primary);">1kg Investment Gold Cast Bar</strong>
        </div>
        <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;font-size:0.88rem;">
          <span style="color:var(--corp-text-muted);">Weight &amp; Standard:</span>
          <span id="modalProdWeight" style="font-family:var(--font-mono);font-weight:600;">1000g (999.9 Fine Gold)</span>
        </div>
        <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;font-size:0.88rem;">
          <span style="color:var(--corp-text-muted);">Voucher Reference:</span>
          <span id="modalVoucherCode" style="font-family:var(--font-mono);font-weight:700;color:#0369A1;">SB-DXB-9842</span>
        </div>
        <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;font-size:0.88rem;">
          <span style="color:var(--corp-text-muted);">Deposit Required (10%):</span>
          <span id="modalDepositVal" style="font-family:var(--font-mono);font-weight:700;color:var(--corp-navy-primary);">39,950 AED</span>
        </div>
        <div style="display:flex;justify-content:space-between;border-top:1px solid var(--corp-border);padding-top:0.75rem;margin-top:0.75rem;font-size:1.15rem;font-weight:700;">
          <span style="color:var(--corp-navy-primary);">Locked Execution Price:</span>
          <span id="modalLockedRate" style="font-family:var(--font-mono);color:#B45309;">399,500 AED</span>
        </div>
      </div>

      <div style="display:flex;flex-direction:column;gap:10px;">
        <button class="btn btn-primary" id="btnLockWhatsApp" style="width:100%;justify-content:center;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91C2.13 13.66 2.59 15.36 3.45 16.86L2.05 22L7.3 20.62C8.75 21.41 10.38 21.83 12.04 21.83C17.5 21.83 21.95 17.38 21.95 11.92C21.95 9.27 20.92 6.78 19.05 4.91C17.18 3.03 14.69 2 12.04 2M12.05 3.67C14.25 3.67 16.31 4.53 17.87 6.09C19.42 7.65 20.28 9.72 20.28 11.92C20.28 16.46 16.58 20.15 12.04 20.15C10.56 20.15 9.11 19.76 7.85 19L7.55 18.83L4.43 19.65L5.26 16.61L5.06 16.29C4.24 14.99 3.8 13.47 3.8 11.91C3.81 7.37 7.5 3.67 12.05 3.67Z"/></svg>
          <span>Confirm &amp; Lock via Trade Desk (WhatsApp)</span>
        </button>
        <button class="btn btn-secondary" onclick="SimhaBullion.closePriceLock()" style="width:100%;justify-content:center;">
          <span>Cancel &amp; Return to Rates</span>
        </button>
      </div>
    </div>
  </div>

  <script src="assets/js/bullion-core.js"></script>
</body>
</html>
"""

# ==============================================================================
# PAGE 1: HOME (index.html) - EDITORIAL LUXURY WHITE HERO
# ==============================================================================
def build_index_html():
    return f"""{get_head("Institutional Physical Precious Metals Trading Desk", "Simha Bullion is Dubai's sovereign physical precious metals trading house. Direct two-way market execution for 999.9 gold kilobars, TT bars, minted bars, and vault custody.", "")}
{get_top_ticker()}
{get_header("home")}

  <!-- EDITORIAL LUXURY HERO (Calibrated Spacing) -->
  <section class="section-white" style="padding: 3.75rem 0 2.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      
      <div style="max-width: 860px;">
        <span class="eyebrow gold">
          DUBAI PHYSICAL BULLION DESK &middot; DIRECT MARKET LIQUIDITY
        </span>

        <h1 style="margin-bottom: 1.25rem; color: var(--corp-navy-primary);">
          The Sovereign Standard in Physical Bullion Trading.
        </h1>

        <p class="lead" style="max-width: 720px; margin-bottom: 2rem;">
          Direct market maker execution for investment-grade gold kilobars, traditional Dubai TT bars, and precision-minted CertiPacks with live two-way interbank spreads, instant 120-second price locks, and segregated Dubai vault custody.
        </p>

        <div style="display:flex; gap: 1rem; flex-wrap: wrap;">
          <a href="products.html" class="btn btn-primary">
            <span>Explore Bullion Catalog</span>
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </a>

          <a href="live-rates.html" class="btn btn-secondary">
            <span>Live Spot Board</span>
          </a>
        </div>
      </div>

      <!-- Operational Metrics (Editorial Horizontal Split) -->
      <div class="hero-stats-grid">
        <div>
          <div class="hero-stat-val">999.9</div>
          <div class="hero-stat-label">Fine Gold Purity Guarantee</div>
        </div>
        <div>
          <div class="hero-stat-val">Zero VAT</div>
          <div class="hero-stat-label">Federal Decree-Law No. 8</div>
        </div>
        <div>
          <div class="hero-stat-val">100%</div>
          <div class="hero-stat-label">Allocated Dubai Vault Custody</div>
        </div>
        <div>
          <div class="hero-stat-val">24/7</div>
          <div class="hero-stat-label">Direct Trading Desk Liquidity</div>
        </div>
      </div>

    </div>
  </section>

  <!-- TWO-WAY LIVE PRICE BOARD SECTION -->
  <section class="section section-warm" style="padding: 3.25rem 0;">
    <div class="container">
      
      <div style="margin-bottom: 1.75rem;">
        <span class="eyebrow">DIRECT MARKET MAKER SPREADS</span>
        <h2>Two-Way Physical Price Board</h2>
        <p class="lead" style="max-width: 720px; margin-bottom: 0;">
          Continuous interbank market maker spreads for retail and institutional transactions. All prices update live against global spot bullion feeds converted at the official UAE Central Bank peg (1 USD = 3.6725 AED).
        </p>
      </div>

      <div class="board-card">
        <div class="board-header">
          <div style="display:flex;align-items:center;gap:8px;font-size:0.82rem;font-weight:600;color:var(--corp-navy-primary);">
            <span class="live-pulse-dot"></span>
            <span>Market Status: <strong>CONTINUOUS DEALING OPEN &middot; SPOT PARITY</strong></span>
          </div>

          <div style="display:flex;align-items:center;gap:12px;">
            <span style="font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">DENOMINATION:</span>
            <div style="display:inline-flex;background:var(--corp-canvas);border:1px solid var(--corp-border);border-radius:4px;padding:2px;">
              <button class="btn btn-sm unit-btn active" data-unit="grams" style="padding:3px 10px;font-size:0.75rem;">Grams</button>
              <button class="btn btn-sm unit-btn" data-unit="tolas" style="padding:3px 10px;font-size:0.75rem;">Tolas</button>
              <button class="btn btn-sm unit-btn" data-unit="ounces" style="padding:3px 10px;font-size:0.75rem;">Troy Oz</button>
              <button class="btn btn-sm unit-btn" data-unit="kilos" style="padding:3px 10px;font-size:0.75rem;">Kilograms</button>
            </div>
          </div>
        </div>

        <div class="board-table-responsive">
        <table class="board-table">
          <thead>
            <tr>
              <th style="width:28%;">Bullion Product &amp; Specification</th>
              <th style="width:14%;">Purity</th>
              <th style="width:18%;">We Sell (Ask) <span style="display:block;font-size:0.68rem;color:#16A34A;text-transform:none;font-weight:600;">(Buy from Us)</span></th>
              <th style="width:18%;">We Buy (Bid) <span style="display:block;font-size:0.68rem;color:#64748B;text-transform:none;font-weight:600;">(Sell to Us)</span></th>
              <th style="width:10%;">Spread</th>
              <th style="width:12%;text-align:right;">Direct Action</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">Au</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">1kg Gold Investment Cast Bar</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Good Delivery Ingot &middot; Serial Numbered</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.9 Fine</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-kilo-ask">399,500 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-kilo-bid">398,300 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.30%</span></td>
              <td style="text-align:right;">
                <button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="kilo-cast-9999">Lock Price</button>
              </td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">TT</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">Ten Tola Bar (TT Bar)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">116.638g &middot; Traditional Dubai Biscuit</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.0 Dubai</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-tt-ask">46,540 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-tt-bid">46,380 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.35%</span></td>
              <td style="text-align:right;">
                <button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="tt-bar-116g">Lock Price</button>
              </td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">24</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">24K Gold Spot (Gram)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Pure Physical Spot Benchmark</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.9 Fine</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-24k-ask">399.35 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-24k-bid">398.15 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">1.20 AED</span></td>
              <td style="text-align:right;">
                <a href="trading-desk.html" class="btn btn-secondary btn-sm">Trade Desk</a>
              </td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">22</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">22K Gold Benchmark (Gram)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Jewelry Wholesale Standard 916.0</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">916.0 Purity</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-22k-ask">365.80 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-22k-bid">364.50 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">1.30 AED</span></td>
              <td style="text-align:right;">
                <a href="trading-desk.html" class="btn btn-secondary btn-sm">Trade Desk</a>
              </td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">995</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">1kg Gold Cast Bar 995.0</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Dubai Traditional Casting Standard</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">995.0 Purity</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-995-ask">397,500 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-995-bid">396,300 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.30%</span></td>
              <td style="text-align:right;">
                <button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="kilo-cast-9950">Lock Price</button>
              </td>
            </tr>
          </tbody>
        </table>
        </div>
      </div>

    </div>
  </section>

  <!-- FEATURED BULLION CATALOG SECTION -->
  <section class="section section-white" style="padding: 3.25rem 0;">
    <div class="container">
      
      <div style="margin-bottom: 2rem;">
        <span class="eyebrow">PHYSICAL ASSET ALLOCATION</span>
        <h2>Curated Bullion Products</h2>
        <p class="lead" style="max-width: 720px; margin-bottom: 0;">
          Manufactured with optical micro-engraving, individual laser serial tracking, and tamper-evident assay security cards. Direct delivery from Dubai vaults.
        </p>
      </div>

      <!-- Category Filter Pills (Silver Removed per User Request) -->
      <div style="display:flex;gap:8px;margin-bottom:2rem;flex-wrap:wrap;">
        <button class="btn btn-sm btn-primary filter-btn active" data-cat="all">All Bullion</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="cast-bars">Cast Kilobars</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="tola-bars">Dubai TT Bars</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="minted-bars">Minted CertiPacks</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="sovereign-coins">Sovereign Coins</button>
      </div>

      <div class="products-catalog-grid">
        <!-- 1. 1kg Cast Bar 999.9 -->
        <div class="product-item-card" data-category="cast-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CAST INGOT</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/gold-kilo-bar.webp" alt="1kg Investment Gold Cast Bar" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1,000 GRAMS</span>
          </div>
          <h3 class="product-card-title">1kg Investment Gold Cast Bar</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Accredited institutional kilobar with individual laser serial numbering and refinery fire assay certificate.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-kilo-cast-9999">399,500 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-kilo-cast-9999">398,300 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="kilo-cast-9999">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 2. Ten Tola Bar -->
        <div class="product-item-card" data-category="tola-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">DUBAI CLASSIC</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/tt-bar.webp" alt="Ten Tola Bar (TT Bar) 999.0" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.0 Dubai</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">116.638 GRAMS</span>
          </div>
          <h3 class="product-card-title">Ten Tola Bar (TT Bar)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            The cornerstone of the Dubai Gold Souq trade. Exactly 116.638 grams of 999.0 fine investment gold biscuit.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-tt-bar-116g">46,540 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-tt-bar-116g">46,380 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="tt-bar-116g">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 3. 100g Minted Bar CertiPack -->
        <div class="product-item-card" data-category="minted-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CERTIPACK BLISTER</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/minted-bar-100g.webp" alt="100g Minted Gold Bar CertiPack" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">100 GRAMS</span>
          </div>
          <h3 class="product-card-title">100g Minted Bar (CertiPack)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Precision-minted gold bar encased in a tamper-evident luxury security CertiPack assay card with hologram.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-minted-100g-certi">40,410 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-minted-100g-certi">39,780 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="minted-100g-certi">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 4. Simha Sovereign 1oz Coin -->
        <div class="product-item-card" data-category="sovereign-coins">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">SOVEREIGN COIN</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/sovereign-coin.webp" alt="Simha Sovereign 1oz Gold Coin" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1 TROY OZ (31.1G)</span>
          </div>
          <h3 class="product-card-title">Simha Sovereign 1oz Gold Coin</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Official 2026 uncirculated commemorative bullion coin struck with authentic Simha geometric lion crest.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-sovereign-1oz-coin">12,650 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-sovereign-1oz-coin">12,420 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="sovereign-1oz-coin">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 5. 50g Minted CertiPack -->
        <div class="product-item-card" data-category="minted-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CERTIPACK BLISTER</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/minted-bar-50g.webp" alt="50g Minted Gold Bar CertiPack" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">50 GRAMS</span>
          </div>
          <h3 class="product-card-title">50g Minted Bar (CertiPack)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Convenient liquid gold denomination with certified refinery assay stamp and tamper-evident serial guarantee.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-minted-50g-certi">20,240 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-minted-50g-certi">19,890 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="minted-50g-certi">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 6. 1kg Gold Cast Bar 995.0 -->
        <div class="product-item-card" data-category="cast-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CAST BENCHMARK</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/gold-kilo-bar.webp" alt="1kg Gold Cast Bar 995.0" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">995.0 Purity</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1,000 GRAMS</span>
          </div>
          <h3 class="product-card-title">1kg Gold Cast Bar 995.0</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Traditional Dubai casting standard kilobar for merchant wholesale trade and jewelry manufacturing.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-kilo-cast-9950">397,500 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-kilo-cast-9950">396,300 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="kilo-cast-9950">
            Lock Buy Price (120s)
          </button>
        </div>
      </div>

    </div>
  </section>

  <!-- SOVEREIGN VAULTING & LOGISTICS (Contrast Deep Navy Section) -->
  <section class="section section-navy" style="padding: 3.5rem 0;">
    <div class="container">
      <div style="max-width:760px;margin-bottom:2.5rem;">
        <span class="eyebrow" style="color:#FDE68A;">INSTITUTIONAL CUSTODY &amp; TRANSIT</span>
        <h2>Allocated Depository &amp; Armored Transport</h2>
        <p class="lead" style="color:#CBD5E1;margin-bottom:0;">
          Safeguard physical precious metal holdings in Dubai's premier high-security sovereign vaults with individual bar allocation, Lloyd's of London insurance, and global armored transport.
        </p>
      </div>

      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:2rem;">
        <div style="background:var(--corp-navy-surface);border:1px solid rgba(255,255,255,0.1);padding:2rem;border-radius:var(--radius-md);">
          <div style="font-family:var(--font-mono);font-size:1.4rem;color:#FBBA03;margin-bottom:0.75rem;">01</div>
          <h3 style="font-size:1.25rem;color:#FFFFFF;margin-bottom:0.75rem;">Allocated &amp; Segregated</h3>
          <p style="font-size:0.9rem;color:#CBD5E1;line-height:1.6;">
            Every bar is registered under your entity with verified serial numbers and certificates. Never commingled.
          </p>
        </div>

        <div style="background:var(--corp-navy-surface);border:1px solid rgba(255,255,255,0.1);padding:2rem;border-radius:var(--radius-md);">
          <div style="font-family:var(--font-mono);font-size:1.4rem;color:#FBBA03;margin-bottom:0.75rem;">02</div>
          <h3 style="font-size:1.25rem;color:#FFFFFF;margin-bottom:0.75rem;">Lloyd's Underwritten</h3>
          <p style="font-size:0.9rem;color:#CBD5E1;line-height:1.6;">
            100% full replacement value insurance underwritten by leading Lloyd's of London syndicates.
          </p>
        </div>

        <div style="background:var(--corp-navy-surface);border:1px solid rgba(255,255,255,0.1);padding:2rem;border-radius:var(--radius-md);">
          <div style="font-family:var(--font-mono);font-size:1.4rem;color:#FBBA03;margin-bottom:0.75rem;">03</div>
          <h3 style="font-size:1.25rem;color:#FFFFFF;margin-bottom:0.75rem;">Armored Transit</h3>
          <p style="font-size:0.9rem;color:#CBD5E1;line-height:1.6;">
            Secure door-to-door transit via Brink's &amp; Transguard across the UAE and DXB Airport airside transfers.
          </p>
        </div>

        <div style="background:var(--corp-navy-surface);border:1px solid rgba(255,255,255,0.1);padding:2rem;border-radius:var(--radius-md);">
          <div style="font-family:var(--font-mono);font-size:1.4rem;color:#FBBA03;margin-bottom:0.75rem;">04</div>
          <h3 style="font-size:1.25rem;color:#FFFFFF;margin-bottom:0.75rem;">Physical Audits</h3>
          <p style="font-size:0.9rem;color:#CBD5E1;line-height:1.6;">
            Quarterly physical inspections with full on-demand physical redemption privileges in Dubai.
          </p>
        </div>
      </div>
    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 2: LIVE RATES & CHARTS (live-rates.html)
# ==============================================================================
def build_live_rates_html():
    return f"""{get_head("Live Bullion Rates & Interactive Terminal", "Real-time streaming physical gold bullion rates in Dubai. Live interbank two-way bid/ask spreads, interactive charts, and investment calculations in AED & USD.", "live-rates.html")}
{get_top_ticker()}
{get_header("rates")}

  <section class="section-white" style="padding: 3.5rem 0 2rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">INTERBANK MARKET FEED</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1rem;">Live Rates &amp; Interactive Terminal</h1>
        <p class="lead" style="max-width:760px;margin-bottom:0;">
          Continuous two-way physical spot pricing for the Dubai marketplace. Streamed live and calibrated against international XAU/USD benchmark feeds with guaranteed Loco Dubai settlement parity.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm" style="padding: 3.25rem 0;">
    <div class="container">
      
      <!-- Rates Board -->
      <div class="board-card" style="margin-bottom:2.5rem;">
        <div class="board-header">
          <div style="display:flex;align-items:center;gap:8px;font-size:0.82rem;font-weight:600;color:var(--corp-navy-primary);">
            <span class="live-pulse-dot"></span>
            <span>Feed Integrity: <strong>ACTIVE LIQUIDITY STREAM (0.4s TICK)</strong></span>
          </div>
        </div>

        <div class="board-table-responsive">
        <table class="board-table">
          <thead>
            <tr>
              <th style="width:28%;">Benchmark Item</th>
              <th style="width:14%;">Purity Standard</th>
              <th style="width:18%;">We Sell (Ask) <span style="display:block;font-size:0.68rem;color:#16A34A;text-transform:none;font-weight:600;">(Buy from Us)</span></th>
              <th style="width:18%;">We Buy (Bid) <span style="display:block;font-size:0.68rem;color:#64748B;text-transform:none;font-weight:600;">(Sell to Us)</span></th>
              <th style="width:10%;">Spread</th>
              <th style="width:12%;text-align:right;">Direct Action</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">24</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">Gold 24K (Per Gram)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Investment Purity 999.9</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.9 Fine</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-24k-ask">399.35 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-24k-bid">398.15 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">1.20 AED</span></td>
              <td style="text-align:right;"><button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="kilo-cast-9999">Lock Rate</button></td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">22</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">Gold 22K (Per Gram)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Jewelry Standard 916.0</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">916.0 Purity</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-22k-ask">365.80 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-22k-bid">364.50 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">1.30 AED</span></td>
              <td style="text-align:right;"><button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="sovereign-1oz-coin">Lock Rate</button></td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">TT</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">Ten Tola Bar (116.638g)</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Classic Dubai TT Bar Ingot</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.0 Dubai</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-tt-ask">46,540 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-tt-bid">46,380 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.35%</span></td>
              <td style="text-align:right;"><button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="tt-bar-116g">Lock Rate</button></td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">Au</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">1kg Gold Investment Cast Bar</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Good Delivery Certified Ingot</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">999.9 Fine</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-kilo-ask">399,500 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-kilo-bid">398,300 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.30%</span></td>
              <td style="text-align:right;"><button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="kilo-cast-9999">Lock Rate</button></td>
            </tr>
            <tr>
              <td>
                <div class="product-cell">
                  <span class="metal-badge">995</span>
                  <div>
                    <strong style="color:var(--corp-navy-primary);display:block;">1kg Gold Cast Bar 995.0</strong>
                    <span style="font-size:0.75rem;color:var(--corp-text-muted);">Traditional Dubai Casting Ingot</span>
                  </div>
                </div>
              </td>
              <td><span class="purity-pill">995.0 Purity</span></td>
              <td>
                <span class="mono-rate ask-rate" id="board-995-ask">397,500 AED</span>
                <span class="vat-zero-pill" style="display:block;width:fit-content;margin-top:3px;font-size:0.65rem;">Zero VAT</span>
              </td>
              <td><span class="mono-rate bid-rate" id="board-995-bid">396,300 AED</span></td>
              <td><span class="mono-rate" style="font-size:0.8rem;color:var(--corp-text-muted)">0.30%</span></td>
              <td style="text-align:right;"><button class="btn btn-primary btn-sm" data-action="lock-price" data-prod-id="kilo-cast-9950">Lock Rate</button></td>
            </tr>
          </tbody>
        </table>
        </div>
      </div>

      <!-- NATIVE INSTITUTIONAL FINANCIAL TERMINAL -->
      <div class="tv-chart-terminal-wrapper">
        <div class="tv-chart-header">
          <div class="tv-chart-title-group">
            <h3>
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FBBA03" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
              Simha Terminal &middot; Institutional Spot Exchange
            </h3>
            <p>Loco Dubai Physical Settlement Feed &middot; Continuous Multi-Asset Index &middot; 5-Second Interval</p>
          </div>
          <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;">
            <div style="display:inline-flex;align-items:center;gap:6px;background:rgba(21,128,61,0.18);border:1px solid rgba(21,128,61,0.35);padding:4px 10px;border-radius:20px;font-size:0.75rem;color:#4ADE80;font-weight:600;">
              <span class="live-pulse-dot" style="margin:0;"></span>
              LIVE 5s FIX
            </div>
          </div>
        </div>

        <!-- Live Spot Summary Bar -->
        <div class="chart-live-stat-bar">
          <div class="chart-stat-item">
            <span class="chart-stat-label">Instrument</span>
            <span class="chart-stat-val" id="chartStatSymbol" style="color:var(--corp-gold);">XAU/USD</span>
          </div>
          <div class="chart-stat-item">
            <span class="chart-stat-label">Live Spot Price</span>
            <span class="chart-stat-val" id="chartLiveSpot">$3,382.40</span>
          </div>
          <div class="chart-stat-item">
            <span class="chart-stat-label">24h High</span>
            <span class="chart-stat-val" id="chartStatHigh">$3,392.10</span>
          </div>
          <div class="chart-stat-item">
            <span class="chart-stat-label">24h Low</span>
            <span class="chart-stat-val" id="chartStatLow">$3,368.50</span>
          </div>
          <div class="chart-stat-item">
            <span class="chart-stat-label">24h Change</span>
            <span class="chart-stat-val" id="chartStatChange" style="color:#10B981;">+$21.60 (+0.64%)</span>
          </div>
        </div>

        <!-- Terminal Interactive Controls Bar -->
        <div class="chart-controls-row">
          <div class="chart-btn-group" id="chartMetalSwitcher">
            <button class="chart-ctrl-btn active" data-chart-metal="gold">XAU/USD (Gold)</button>
            <button class="chart-ctrl-btn" data-chart-metal="silver">XAG/USD (Silver)</button>
            <button class="chart-ctrl-btn" data-chart-metal="platinum">XPT/USD (Platinum)</button>
          </div>

          <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
            <div class="chart-btn-group" id="chartTypeSwitcher">
              <button class="chart-ctrl-btn active" data-chart-type="area">Area</button>
              <button class="chart-ctrl-btn" data-chart-type="candles">Candles</button>
            </div>
            <div class="chart-btn-group" id="chartTfSwitcher">
              <button class="chart-ctrl-btn active" data-chart-tf="1D">1D</button>
              <button class="chart-ctrl-btn" data-chart-tf="1W">1W</button>
              <button class="chart-ctrl-btn" data-chart-tf="1M">1M</button>
              <button class="chart-ctrl-btn" data-chart-tf="1Y">1Y</button>
              <button class="chart-ctrl-btn" data-chart-tf="ALL">ALL</button>
            </div>
          </div>
        </div>

        <!-- Custom Native Chart Canvas Container -->
        <div id="simha_native_chart" class="tv-chart-container-box"></div>
      </div>

      <!-- Financial Valuation & Price Lock Suite Row -->
      <div style="display:grid;grid-template-columns:1.15fr 0.85fr;gap:2rem;">
        
        <!-- Live Value Calculator -->
        <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-md);padding:1.75rem;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:1.25rem;">
            <div>
              <h3 style="font-size:1.35rem;color:var(--corp-navy-primary);margin:0 0 0.25rem;">Bullion Spot Valuation Calculator</h3>
              <p style="font-size:0.82rem;color:var(--corp-text-muted);margin:0;">Real-time purchase (ask) and buyback (bid) calculation bound to live 1-second spot rate.</p>
            </div>
            <span style="font-size:0.72rem;background:var(--corp-canvas-elevated);border:1px solid var(--corp-border);padding:3px 8px;border-radius:4px;font-weight:600;color:var(--corp-navy-primary);">
              Live 1s Feed
            </span>
          </div>

          <div style="display:flex;flex-direction:column;gap:14px;">
            <div class="form-group">
              <label for="calcKarat">Precious Metal &amp; Grade</label>
              <select id="calcKarat">
                <option value="24k" selected>Gold 24K (999.9 Fine Investment Ingot)</option>
                <option value="995">Gold 995.0 (Dubai Casting Benchmark)</option>
                <option value="22k">Gold 22K (916.0 Sovereign Standard)</option>
                <option value="21k">Gold 21K (875.0 Middle East Standard)</option>
                <option value="18k">Gold 18K (750.0 Alloy Benchmark)</option>
                <option value="silver">Silver 999.0 (Fine Physical Ingot)</option>
              </select>
            </div>

            <div style="display:grid;grid-template-columns:1.2fr 0.8fr;gap:12px;">
              <div class="form-group">
                <label for="calcWeight">Quantity / Net Weight</label>
                <input type="number" id="calcWeight" value="100" min="1" step="any">
              </div>
              <div class="form-group">
                <label for="calcUnit">Denomination Unit</label>
                <select id="calcUnit">
                  <option value="grams" selected>Grams (g)</option>
                  <option value="tolas">Tolas (TT / 11.66g)</option>
                  <option value="ounces">Troy Ounces (oz / 31.10g)</option>
                  <option value="kilos">Kilograms (kg / 1000g)</option>
                </select>
              </div>
            </div>

            <div style="background:var(--corp-canvas-elevated);border:1px solid var(--corp-border);border-radius:6px;padding:1.15rem;margin-top:0.25rem;">
              <div style="display:flex;justify-content:space-between;margin-bottom:0.5rem;font-size:0.86rem;">
                <span style="color:var(--corp-text-muted);">Institutional Buyback Rate (Bid):</span>
                <span class="mono-rate" id="calcResBid" style="color:var(--corp-text-secondary);font-weight:700;">39,780 AED</span>
              </div>
              <div style="display:flex;justify-content:space-between;border-top:1px solid var(--corp-border);padding-top:0.6rem;font-size:1.1rem;font-weight:700;">
                <span style="color:var(--corp-navy-primary);">Direct Purchase Price (Ask):</span>
                <span class="mono-rate" id="calcResAsk" style="color:#B45309;">40,410 AED</span>
              </div>
            </div>

            <button class="btn btn-primary" style="width:100%;justify-content:center;margin-top:0.25rem;font-weight:600;" data-action="lock-price" data-prod-id="minted-100g-certi">
              Lock This Live Valuation (120s Session)
            </button>
          </div>
        </div>

        <!-- 120s Execution & Settlement Protocol Card -->
        <div style="background:var(--corp-navy-primary);color:#FFFFFF;border-radius:var(--radius-md);padding:1.75rem;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <div style="display:inline-flex;align-items:center;gap:6px;background:rgba(251,186,3,0.15);border:1px solid rgba(251,186,3,0.3);padding:4px 10px;border-radius:20px;font-size:0.75rem;color:var(--corp-gold);font-weight:600;margin-bottom:1rem;">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
              SOVEREIGN PRICE LOCK PROTOCOL
            </div>
            <h3 style="font-size:1.35rem;color:#FFFFFF;margin:0 0 0.75rem;">120-Second Direct Trade Lock Guarantee</h3>
            <p style="font-size:0.85rem;color:#CBD5E1;line-height:1.6;margin-bottom:1.25rem;">
              Protect high-volume precious metals transactions against intra-minute spot market slippage. Once initiated, your quote is fixed for 120 seconds while routing to the DMCC dealing floor.
            </p>
            <ul style="list-style:none;padding:0;margin:0 0 1.5rem;display:flex;flex-direction:column;gap:10px;font-size:0.82rem;color:#E2E8F0;">
              <li style="display:flex;align-items:center;gap:8px;">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FBBA03" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
                Zero UAE VAT on 995.0+ purity investment bullion
              </li>
              <li style="display:flex;align-items:center;gap:8px;">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FBBA03" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
                Instant settlement via DMCC vault ledger or secure collection
              </li>
              <li style="display:flex;align-items:center;gap:8px;">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#FBBA03" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
                Full serialized certification &amp; assayed purity guarantee
              </li>
            </ul>
          </div>

          <div style="display:flex;flex-direction:column;gap:10px;">
            <a href="https://wa.me/971585689509?text=Hello%20Simha%20Bullion%2C%20I%20would%20like%20to%20execute%20a%20spot%20bullion%20order%20under%20the%20120s%20price%20lock." target="_blank" rel="noopener noreferrer" class="btn btn-gold" style="width:100%;justify-content:center;font-weight:700;">
              Direct Trader Desk (WhatsApp Hotline)
            </a>
            <div style="text-align:center;font-size:0.75rem;color:#94A3B8;">
              Dealing Desk Hours: Monday &ndash; Saturday, 09:00 &ndash; 19:30 GST (Dubai Time)
            </div>
          </div>
        </div>

      </div>

    </div>
  </section>

  <!-- Native Institutional Lightweight Financial Charting Engine (Open-Source Standalone) -->
  <script src="assets/js/lightweight-charts.standalone.production.js"></script>

{get_footer()}
"""

# ==============================================================================
# PAGE 3: PHYSICAL BULLION (products.html)
# ==============================================================================
def build_products_html():
    return f"""{get_head("Investment Gold Products & Certified Bullion", "Catalog of 999.9 physical investment gold kilobars, traditional Dubai TT bars, minted CertiPacks, and commemorative sovereign coins. Zero UAE VAT.", "products.html")}
{get_top_ticker()}
{get_header("products")}

  <section class="section-white" style="padding: 3.5rem 0 2rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">PRECIOUS METALS INVENTORY</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1rem;">Physical Bullion Catalog</h1>
        <p class="lead" style="max-width:760px;margin-bottom:0;">
          Accredited investment-grade bars and sovereign minted coins. Manufactured with laser serial tracking, tamper-evident CertiPack blisters, and zero VAT eligibility under UAE Federal Law.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm" style="padding: 3.25rem 0;">
    <div class="container">
      
      <!-- Filter Pills (100% Gold Focus) -->
      <div style="display:flex;gap:8px;margin-bottom:2rem;flex-wrap:wrap;">
        <button class="btn btn-sm btn-primary filter-btn active" data-cat="all">All Bullion</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="cast-bars">Cast Kilobars</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="tola-bars">Dubai TT Bars</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="minted-bars">Minted CertiPacks</button>
        <button class="btn btn-sm btn-secondary filter-btn" data-cat="sovereign-coins">Sovereign Coins</button>
      </div>

      <div class="products-catalog-grid">
        <!-- 1. 1kg Cast Bar 999.9 -->
        <div class="product-item-card" data-category="cast-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CAST INGOT</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/gold-kilo-bar.webp" alt="1kg Investment Gold Cast Bar" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1,000 GRAMS</span>
          </div>
          <h3 class="product-card-title">1kg Investment Gold Cast Bar</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Accredited institutional kilobar with individual laser serial numbering and refinery fire assay certificate.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-kilo-cast-9999">399,500 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-kilo-cast-9999">398,300 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="kilo-cast-9999">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 2. Ten Tola Bar -->
        <div class="product-item-card" data-category="tola-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">DUBAI CLASSIC</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/tt-bar.webp" alt="Ten Tola Bar (TT Bar) 999.0" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.0 Dubai</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">116.638 GRAMS</span>
          </div>
          <h3 class="product-card-title">Ten Tola Bar (TT Bar)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            The cornerstone of the Dubai Gold Souq trade. Exactly 116.638 grams of 999.0 fine investment gold biscuit.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-tt-bar-116g">46,540 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-tt-bar-116g">46,380 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="tt-bar-116g">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 3. 100g Minted Bar CertiPack -->
        <div class="product-item-card" data-category="minted-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CERTIPACK BLISTER</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/minted-bar-100g.webp" alt="100g Minted Gold Bar CertiPack" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">100 GRAMS</span>
          </div>
          <h3 class="product-card-title">100g Minted Bar (CertiPack)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Precision-minted gold bar encased in a tamper-evident luxury security CertiPack assay card with hologram.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-minted-100g-certi">40,410 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-minted-100g-certi">39,780 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="minted-100g-certi">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 4. Simha Sovereign 1oz Coin -->
        <div class="product-item-card" data-category="sovereign-coins">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">SOVEREIGN COIN</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/sovereign-coin.webp" alt="Simha Sovereign 1oz Gold Coin" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1 TROY OZ (31.1G)</span>
          </div>
          <h3 class="product-card-title">Simha Sovereign 1oz Gold Coin</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Official 2026 uncirculated commemorative bullion coin struck with authentic Simha geometric lion crest.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-sovereign-1oz-coin">12,650 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-sovereign-1oz-coin">12,420 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="sovereign-1oz-coin">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 5. 50g Minted CertiPack -->
        <div class="product-item-card" data-category="minted-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CERTIPACK BLISTER</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/minted-bar-50g.webp" alt="50g Minted Gold Bar CertiPack" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">999.9 Fine</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">50 GRAMS</span>
          </div>
          <h3 class="product-card-title">50g Minted Bar (CertiPack)</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Convenient liquid gold denomination with certified refinery assay stamp and tamper-evident serial guarantee.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-minted-50g-certi">20,240 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-minted-50g-certi">19,890 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="minted-50g-certi">
            Lock Buy Price (120s)
          </button>
        </div>

        <!-- 6. 1kg Gold Cast Bar 995.0 -->
        <div class="product-item-card" data-category="cast-bars">
          <div class="product-card-topbar">
            <span class="eyebrow" style="margin:0;color:var(--corp-text-muted);font-size:0.75rem;font-weight:700;">CAST BENCHMARK</span>
            <span class="vat-zero-pill">Zero UAE VAT</span>
          </div>
          <div class="product-thumb-holder">
            <img src="assets/img/products/gold-kilo-bar.webp" alt="1kg Gold Cast Bar 995.0" loading="lazy">
          </div>
          <div class="product-spec-row">
            <span class="purity-pill">995.0 Purity</span>
            <span style="font-family:var(--font-mono);font-size:0.75rem;color:var(--corp-text-muted);font-weight:600;">1,000 GRAMS</span>
          </div>
          <h3 class="product-card-title">1kg Gold Cast Bar 995.0</h3>
          <p style="font-size:0.85rem;color:var(--corp-text-secondary);margin-bottom:1rem;flex:1;">
            Traditional Dubai casting standard kilobar for merchant wholesale trade and jewelry manufacturing.
          </p>
          <div class="product-pricing-box">
            <div>
              <div style="font-size:0.7rem;color:#16A34A;font-weight:700;text-transform:uppercase;">WE SELL (ASK)</div>
              <div class="mono-rate" style="font-size:1.15rem;color:var(--corp-navy-primary);" id="prod-price-kilo-cast-9950">397,500 AED</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:0.7rem;color:var(--corp-text-muted);font-weight:600;text-transform:uppercase;">WE BUY (BID)</div>
              <div class="mono-rate" style="font-size:0.85rem;color:var(--corp-text-secondary);" id="prod-bid-kilo-cast-9950">396,300 AED</div>
            </div>
          </div>
          <button class="btn btn-primary" style="width:100%;justify-content:center;" data-action="lock-price" data-prod-id="kilo-cast-9950">
            Lock Buy Price (120s)
          </button>
        </div>
      </div>

    </div>
  </section>
      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 4: TRADING DESK & LIQUIDITY (trading-desk.html)
# ==============================================================================
def build_trading_desk_html():
    return f"""{get_head("Institutional Bullion Trading Desk", "Direct institutional physical precious metals dealing desk in Dubai. Two-way physical liquidity, wholesale jeweler consignment, scrap gold buyback, and price-lock facilities.", "trading-desk.html")}
{get_top_ticker()}
{get_header("trading")}

  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">INSTITUTIONAL LIQUIDITY FACILITY</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">Physical Bullion Trading Desk</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2rem;">
          Direct wholesale physical precious metals execution for family offices, jewelry manufacturers, banks, and authorized market participants. Loco Dubai settlement, secure wire clearance, and allocated vault transfers.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm">
    <div class="container">
      
      <!-- Architectural Editorial Rows -->
      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">WHOLESALE LIQUIDITY</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Two-Way Market Maker Spreads</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">LOCO DUBAI &bull; 999.9 KILOBARS &bull; TT BARS</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            We provide continuous firm bid and ask quotations across wholesale volumes of Good Delivery gold kilobars, 1kg 995 bullion ingots, and traditional Dubai tola bars. Transparent execution with guaranteed physical buyback at razor-thin margins.
          </p>
          <a href="live-rates.html" class="btn btn-primary btn-sm">Inspect Live Rates</a>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">JEWELER ALLOCATION</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Jewelry Manufacturer Consignment</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">DEIRA GOLD SOUQ &bull; CASTING GRAIN &bull; TOLLING</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Tailored physical allocation lines designed specifically for Dubai Gold Souq jewelry casting workshops, manufacturers, and retail chains. Daily morning and afternoon Dubai fixings execution with flexible physical pickup.
          </p>
          <a href="contact.html" class="btn btn-secondary btn-sm">Inquire on Facility</a>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">METALLURGICAL REFINERY OFF-TAKE</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Scrap Gold &amp; Doré Buyback Desk</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">ISO 17025 ASSAY &bull; INDUCTION SMELTING &bull; SAME-DAY WIRE</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Direct monetization channel for scrap jewelry, melting dore, and high-karat bars. Backed by state-of-the-art induction melting and ISO 17025 accredited laboratory fire assaying at Simha Refinery, settlements are executed on exact fine gold content within 2 to 4 hours.
          </p>
          <a href="contact.html" class="btn btn-secondary btn-sm">Submit Scrap Consignment</a>
        </div>
      </div>

      <!-- 4-Step Execution Workflow -->
      <div style="margin-top:4rem;">
        <span class="eyebrow">CLEARANCE PROTOCOL</span>
        <h2 style="font-size:2rem;margin-bottom:2rem;">Institutional Execution Workflow</h2>

        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1.5rem;">
          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-sm);padding:1.5rem;">
            <div style="font-family:var(--font-mono);font-size:1.6rem;font-weight:700;color:var(--corp-navy-primary);margin-bottom:0.5rem;">01</div>
            <h4 style="margin-bottom:0.5rem;">Quote Request</h4>
            <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Request live firm quotes over phone, WhatsApp VIP line, or the digital terminal.</p>
          </div>

          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-sm);padding:1.5rem;">
            <div style="font-family:var(--font-mono);font-size:1.6rem;font-weight:700;color:var(--corp-navy-primary);margin-bottom:0.5rem;">02</div>
            <h4 style="margin-bottom:0.5rem;">Price Lock</h4>
            <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Spot price is locked for 120s and a binding electronic trade confirmation ticket is generated.</p>
          </div>

          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-sm);padding:1.5rem;">
            <div style="font-family:var(--font-mono);font-size:1.6rem;font-weight:700;color:var(--corp-navy-primary);margin-bottom:0.5rem;">03</div>
            <h4 style="margin-bottom:0.5rem;">Fund Settlement</h4>
            <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Clearance via UAE Central Bank FTS (AED) or multi-currency SWIFT wire transfers.</p>
          </div>

          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-sm);padding:1.5rem;">
            <div style="font-family:var(--font-mono);font-size:1.6rem;font-weight:700;color:var(--corp-navy-primary);margin-bottom:0.5rem;">04</div>
            <h4 style="margin-bottom:0.5rem;">Physical Fulfillment</h4>
            <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Physical collection at VIP suite or secure armored transit via Brink's / Transguard.</p>
          </div>
        </div>
      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 5: VAULT CUSTODY (vault-custody.html)
# ==============================================================================
def build_vault_custody_html():
    return f"""{get_head("Institutional Depository & Vault Custody Dubai", "Segregated and allocated physical gold vaulting in Dubai. 100% insured by Lloyd's of London, audited bar registration, and armored transit.", "vault-custody.html")}
{get_top_ticker()}
{get_header("vault")}

  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">SECURE VAULTING &amp; LOGISTICS</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">Institutional Vault Custody &amp; Armored Transit</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2rem;">
          Secure allocated and segregated physical gold storage in Dubai. Backed by Lloyd's of London underwritten insurance, individual serialized bar registration, and regular physical audits.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm">
    <div class="container">
      
      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">SEGREGATED ASSET SAFETY</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Allocated Bar Holding</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">SERIALIZED CUSTODY &bull; NEVER COMMINGLED</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Your bullion bars are strictly allocated under your corporate or individual entity name with exact serial numbers, refinery hallmarks, and weight registers recorded on your custody certificate. Assets remain your legal property at all times and cannot be loaned or rehypothecated.
          </p>
          <a href="contact.html" class="btn btn-primary btn-sm">Open Custody Account</a>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">INSURANCE SECURITY</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">100% Lloyd's of London Underwritten</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">FULL REPLACEMENT POLICY &bull; PHYSICAL RISK COVER</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Every gram of vaulted physical gold is backed by 100% full-replacement value insurance underwritten by leading Lloyd's syndicates, covering physical loss, transit, and depository risks.
          </p>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">ARMORED FREIGHT</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Transguard &amp; Brink's Logistics</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">DOOR-TO-DOOR &bull; DXB AIRPORT AIRSIDE TRANSFER</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Armored door-to-door transit across the UAE or direct tarmac hand-off at Dubai International Airport (DXB) Free Zone for global export. Customs documentation, security airlocks, and escorted air transport.
          </p>
        </div>
      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 6: BOARD OF DIRECTORS (team.html) - EXACT REPLICA OF REFINERY
# ==============================================================================
def build_team_html():
    return f"""{get_head("Board of Directors & Governance", "Meet the executive leadership and board of directors of Simha Bullion: Mehulkumar Bhatt, Yahya Abu Matar Alsuwaidi, and Mahaveer Chand Bhandari.", "team.html")}
{get_top_ticker()}
{get_header("team")}

  <!-- EDITORIAL HERO HEADER (Exact Simha Refinery TeamPage Style) -->
  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">CORPORATE GOVERNANCE</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">Board of Directors</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2.5rem;">
          Simha Bullion is governed by an executive board combining decades of international bullion trading, sovereign GCC governmental relations, institutional treasury management, and bilateral precious metals corridors in Dubai.
        </p>

        <!-- Quick Metrics Bar -->
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1.5rem;padding-top:1.5rem;border-top:1px solid var(--corp-border);">
          <div>
            <span style="font-family:var(--font-mono);font-size:1.5rem;font-weight:700;color:var(--corp-navy-primary);display:block;">03</span>
            <span style="font-size:0.78rem;color:var(--corp-text-muted);text-transform:uppercase;letter-spacing:0.06em;">Board Directors</span>
          </div>
          <div>
            <span style="font-family:var(--font-mono);font-size:1.5rem;font-weight:700;color:var(--corp-navy-primary);display:block;">100%</span>
            <span style="font-size:0.78rem;color:var(--corp-text-muted);text-transform:uppercase;letter-spacing:0.06em;">OECD Due Diligence</span>
          </div>
          <div>
            <span style="font-family:var(--font-mono);font-size:1.5rem;font-weight:700;color:var(--corp-navy-primary);display:block;">Zero VAT</span>
            <span style="font-size:0.78rem;color:var(--corp-text-muted);text-transform:uppercase;letter-spacing:0.06em;">Investment Metals</span>
          </div>
          <div>
            <span style="font-family:var(--font-mono);font-size:1.5rem;font-weight:700;color:var(--corp-navy-primary);display:block;">Dubai, UAE</span>
            <span style="font-size:0.78rem;color:var(--corp-text-muted);text-transform:uppercase;letter-spacing:0.06em;">Global Bullion Hub</span>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- UNIFIED BOARD OF DIRECTORS GALLERY -->
  <section class="section section-warm">
    <div class="container">
      
      <div style="margin-bottom: 3rem;">
        <span class="eyebrow">EXECUTIVE LEADERSHIP</span>
        <h2 style="font-size:2.2rem;color:var(--corp-navy-primary);margin:0 0 0.5rem;">Leadership Roster</h2>
        <p style="color:var(--corp-text-secondary);font-size:0.95rem;margin:0;max-width:720px;">
          Steering Simha Bullion's physical market maker liquidity, bilateral sovereign trade corridors, and institutional vaulting with unified corporate governance.
        </p>
      </div>

      <!-- The 3 Mandated Board Members in Exact 4:5 Cards -->
      <div class="team-gallery-grid">
        
        <!-- 1. Mehulkumar Bhatt -->
        <div class="team-director-card">
          <div class="team-portrait-wrap">
            <img src="assets/img/team/mehul-bhatt.webp" alt="Mehulkumar Bhatt" class="team-portrait-img" loading="eager">
            <div class="team-badge-overlay">
              <span class="num">01</span>
              <span class="div"></span>
              <span class="role">FOUNDER &amp; STRATEGIC DIRECTOR</span>
            </div>
          </div>
          <div class="team-info-body">
            <h3 class="team-director-name">Mehulkumar Bhatt</h3>
            <div class="team-director-title">Founder &amp; Strategic Director</div>
            <div class="team-focus-tag">Strategic Decision Making &bull; International Relations</div>
            <p class="team-bio-text">
              Founder of Simha Precious Metals and principal architect of the group's physical trading corridors and international bullion infrastructure across Asia, Europe, and the Middle East. Mehul directs corporate capital strategy, physical bullion sourcing treaties, and bilateral sovereign trading agreements.
            </p>
            <ul class="team-mandate-bullets">
              <li>Founder and principal strategic decision maker for Simha Bullion</li>
              <li>Architect of bilateral precious metals trade corridors across Asia &amp; Africa</li>
              <li>Oversees sovereign commercial partnerships and institutional investment consortia</li>
              <li>Steers corporate capital deployment, physical liquidity, and global expansion</li>
            </ul>
          </div>
        </div>

        <!-- 2. Yahya Abu Matar Alsuwaidi -->
        <div class="team-director-card">
          <div class="team-portrait-wrap">
            <img src="assets/img/team/yahya-alsuwaidi.webp" alt="Yahya Abu Matar Alsuwaidi" class="team-portrait-img" loading="eager">
            <div class="team-badge-overlay">
              <span class="num">02</span>
              <span class="div"></span>
              <span class="role">BOARD OF DIRECTORS</span>
            </div>
          </div>
          <div class="team-info-body">
            <h3 class="team-director-name">Yahya Alsuwaidi</h3>
            <div class="team-director-title">Director &mdash; GCC Coordination &amp; Government Relations</div>
            <div class="team-focus-tag">GCC Coordination &bull; Government Relations</div>
            <p class="team-bio-text">
              Senior sovereign affairs and regional relations director directing governmental liaison, federal compliance integration, and inter-governmental economic coordination across the United Arab Emirates and the wider Gulf Cooperation Council (GCC).
            </p>
            <ul class="team-mandate-bullets">
              <li>Leads high-level liaison with UAE federal ministries and regulatory departments</li>
              <li>Coordinates GCC-wide government relations, customs protocols, and trade alignment</li>
              <li>Ensures bullion trading operations harmonize with national industrial development agendas</li>
              <li>Facilitates institutional and sovereign investor relationships within the Arabian Gulf</li>
            </ul>
          </div>
        </div>

        <!-- 3. Mahaveer Chand Bhandari -->
        <div class="team-director-card">
          <div class="team-portrait-wrap">
            <img src="assets/img/team/mahaveer-bhandari.webp" alt="Mahaveer Chand Bhandari" class="team-portrait-img" loading="eager">
            <div class="team-badge-overlay">
              <span class="num">03</span>
              <span class="div"></span>
              <span class="role">BOARD OF DIRECTORS</span>
            </div>
          </div>
          <div class="team-info-body">
            <h3 class="team-director-name">Mahaveer Bhandari</h3>
            <div class="team-director-title">Director &mdash; Finance &amp; Treasury</div>
            <div class="team-focus-tag">Finance &bull; Treasury Liquidity Management</div>
            <p class="team-bio-text">
              Directs Simha Bullion's financial architecture, institutional treasury operations, liquidity management, and physical bullion clearing facilities. Mahaveer ensures robust balance sheet strength and capital efficiency for high-volume precious metals transactions.
            </p>
            <ul class="team-mandate-bullets">
              <li>Directs physical bullion trading liquidity, bank settlements, and currency hedging</li>
              <li>Formulates capital allocation models for high-throughput bullion clearing operations</li>
              <li>Manages institutional banking relationships and trade finance credit lines</li>
              <li>Enforces rigorous treasury risk controls and independent fiscal auditing compliance</li>
            </ul>
          </div>
        </div>

      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 7: ABOUT US (about.html)
# ==============================================================================
def build_about_html():
    return f"""{get_head("About Simha Bullion | Heritage & Ecosystem", "Discover Simha Bullion, part of the Simha Precious Metals ecosystem. Sovereign physical gold dealing and Dubai trading infrastructure.", "about.html")}
{get_top_ticker()}
{get_header("about")}

  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">THE SIMHA ECOSYSTEM</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">The Sovereign Gateway to Physical Gold</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2rem;">
          Headquartered in Dubai &mdash; the historic "City of Gold" &mdash; Simha Bullion operates at the nexus of global physical precious metals flows, linking producers, institutional investors, and sovereign treasuries.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm">
    <div class="container">
      
      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">METALLURGICAL SYNERGY</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Symbiosis with Simha Refinery</h3>
        </div>
        <div>
          <p style="margin-bottom:1.2rem;">
            Unlike standard paper brokers or retail intermediaries, Simha Bullion is directly underpinned by the heavy metallurgical infrastructure of Simha Refinery in Dubai. Every investment bar offered through our dealing desk benefits from end-to-end provenance: from raw doré assaying and induction smelting to chemical hydrometallurgical aqua regia refining.
          </p>
          <p style="margin-bottom:1.5rem;">
            This direct industrial affiliation guarantees superior ingot finish, zero supply bottlenecks, verified 999.9 purity, and razor-thin maker spreads unmatched by non-refining trading desks.
          </p>
          <div style="display:flex;gap:1rem;">
            <a href="products.html" class="btn btn-primary btn-sm">Explore Bullion Catalog</a>
            <a href="trading-desk.html" class="btn btn-secondary btn-sm">Trading Desk</a>
          </div>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">DUBAI MARKET ADVANTAGE</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Loco Dubai Global Clearing</h3>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Positioned in the UAE's world-class logistics and trade corridors, Simha Bullion bridges physical flows across Asia, Africa, and Europe with zero tax friction, bonded customs airlocks, and same-day secure depository settlements.
          </p>
        </div>
      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 8: COMPLIANCE & ZERO VAT (compliance.html)
# ==============================================================================
def build_compliance_html():
    return f"""{get_head("Compliance, AML/CFT & Zero UAE VAT Policy", "Regulatory disclosures, UAE Good Delivery compliance, Zero VAT under Federal Decree-Law No. 8, and goAML KYC procedures at Simha Bullion.", "compliance.html")}
{get_top_ticker()}
{get_header("compliance")}

  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">REGULATORY INTEGRITY</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">Compliance, AML &amp; Zero UAE VAT</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2rem;">
          Simha Bullion operates in strict adherence with UAE Federal Financial Intelligence regulations, Dubai Economy licensing, and international OECD supply chain standards.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm">
    <div class="container">
      
      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">STATUTORY TAX CODE</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">UAE Zero VAT on Investment Precious Metals</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">FEDERAL DECREE-LAW NO. 8 &bull; ARTICLE 47</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Under Article 47 of the UAE Executive Regulations for Federal Decree-Law No. 8 of 2017 on Value Added Tax (VAT), the supply of investment precious metals (gold of 99% purity or higher in tradeable bar or coin format) is subject to the **Zero-Rating VAT rate (Zero UAE VAT)**. Simha Bullion supplies only certified investment-grade bullion compliant with these statutory thresholds.
          </p>
          <span class="vat-zero-pill">100% Tax-Exempt Investment Status</span>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">ANTI-MONEY LAUNDERING</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">goAML FIU Integration</h3>
          <div style="font-family:var(--font-mono);font-size:0.82rem;color:var(--corp-text-muted);">UAE FIU &bull; REAL-TIME SANCTIONS SCREENING</div>
        </div>
        <div>
          <p style="margin-bottom:1rem;">
            Fully integrated with the UAE Financial Intelligence Unit (FIU) goAML platform for automated suspicious transaction monitoring, PEP verification, and United Nations / UAE Consolidated sanctions screening.
          </p>
        </div>
      </div>

      <div class="editorial-row">
        <div>
          <span class="eyebrow" style="color:var(--corp-text-muted)">ONBOARDING REQUIREMENTS</span>
          <h3 style="margin:0.2rem 0 0.5rem;color:var(--corp-navy-primary);">Client Due Diligence (KYC)</h3>
        </div>
        <div>
          <p style="margin-bottom:1.25rem;">
            All institutional and individual counterparties must undergo tiered KYC onboarding prior to executing trade orders exceeding statutory cash or transaction thresholds.
          </p>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5rem;">
            <div style="background:#FFFFFF;border:1px solid var(--corp-border);padding:1.25rem;border-radius:4px;">
              <strong style="color:var(--corp-navy-primary);display:block;margin-bottom:0.5rem;">Corporate Account:</strong>
              <ul style="font-size:0.82rem;color:var(--corp-text-secondary);list-style:none;display:flex;flex-direction:column;gap:4px;">
                <li>&bull; Trade License &amp; Certificate of Incorporation</li>
                <li>&bull; MOA / Articles of Association</li>
                <li>&bull; UBO Declaration (&ge; 25% ownership)</li>
                <li>&bull; Authorized Signatory Passports &amp; EID</li>
              </ul>
            </div>
            <div style="background:#FFFFFF;border:1px solid var(--corp-border);padding:1.25rem;border-radius:4px;">
              <strong style="color:var(--corp-navy-primary);display:block;margin-bottom:0.5rem;">Individual Account:</strong>
              <ul style="font-size:0.82rem;color:var(--corp-text-secondary);list-style:none;display:flex;flex-direction:column;gap:4px;">
                <li>&bull; Valid Passport with UAE Entry / Visa</li>
                <li>&bull; Emirates ID Card (UAE Residents)</li>
                <li>&bull; Proof of Address (Utility bill)</li>
                <li>&bull; Declaration of Source of Funds</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# PAGE 9: CONTACT & VIP SUITE (contact.html)
# ==============================================================================
def build_contact_html():
    return f"""{get_head("Contact Trade Desk & VIP Showroom", "Contact Simha Bullion's trading desk in Dubai. Visit our Deira Gold Souq VIP suite or corporate headquarters, or connect via direct trader hotline.", "contact.html")}
{get_top_ticker()}
{get_header("contact")}

  <section class="section-white" style="padding: 5.5rem 0 3.5rem; border-bottom: 1px solid var(--corp-border);">
    <div class="container">
      <div style="max-width: 840px;">
        <span class="eyebrow gold">VIP DEALING SUITE</span>
        <h1 style="color:var(--corp-navy-primary);margin-bottom:1.25rem;">Contact Dealing Desk</h1>
        <p class="lead" style="max-width:760px;margin-bottom:2rem;">
          Execute physical bullion acquisitions, arrange vault inspections, or discuss institutional liquidity facilities with our senior bullion dealers in Dubai.
        </p>
      </div>
    </div>
  </section>

  <section class="section section-warm">
    <div class="container">
      
      <div style="display:grid;grid-template-columns:1fr 1.2fr;gap:3rem;align-items:start;">
        
        <!-- Left: Office Locations & Contacts -->
        <div>
          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-md);padding:2rem;margin-bottom:1.5rem;">
            <span class="eyebrow" style="color:var(--corp-text-muted)">HEADQUARTERS</span>
            <h3 style="color:var(--corp-navy-primary);margin:0.25rem 0 1rem;">Corporate Head Office</h3>
            <p style="font-size:0.92rem;color:var(--corp-text-secondary);line-height:1.7;margin-bottom:1.25rem;">
              Meydan Grandstand, 6th Floor<br>
              Meydan Road, Nad Al Sheba<br>
              Dubai, United Arab Emirates
            </p>
            <div style="display:flex;flex-direction:column;gap:8px;font-size:0.88rem;">
              <div><strong>Trader Hotline:</strong> <span style="font-family:var(--font-mono);color:var(--corp-navy-primary);font-weight:700;">+971 58 568 9509</span></div>
              <div><strong>Direct WhatsApp:</strong> <span style="font-family:var(--font-mono);color:var(--corp-navy-primary);font-weight:700;">+971 58 568 9509</span></div>
              <div><strong>Institutional Inquiries:</strong> contact@simhabullion.com</div>
              <div><strong>Treasury Clearing:</strong> treasury@simhabullion.com</div>
            </div>
          </div>

          <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-md);padding:2rem;">
            <span class="eyebrow" style="color:var(--corp-text-muted)">PHYSICAL TRADING SUITES</span>
            <div style="margin-bottom:1.25rem;">
              <strong style="color:var(--corp-navy-primary);display:block;">Deira Gold Souq VIP Trading Lounge</strong>
              <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Direct physical bar inspection, coin allocation, and OTC wholesale settlement suite.</p>
            </div>
            <div>
              <strong style="color:var(--corp-navy-primary);display:block;">Dubai Financial District Private Suite</strong>
              <p style="font-size:0.85rem;color:var(--corp-text-secondary);">Institutional depository allocations, customs clearance, and armored transit.</p>
            </div>
          </div>
        </div>

        <!-- Right: Inquiry Form -->
        <div style="background:#FFFFFF;border:1px solid var(--corp-border);border-radius:var(--radius-md);padding:2.5rem;">
          <span class="eyebrow" style="color:var(--corp-text-muted)">INSTITUTIONAL REQUISITION</span>
          <h3 style="color:var(--corp-navy-primary);margin:0.25rem 0 0.5rem;">Trade Desk Order Requisition</h3>
          <p style="font-size:0.88rem;color:var(--corp-text-secondary);margin-bottom:1.75rem;">
            Submit your trade requisition to receive a verified price quotation and lock confirmation.
          </p>

          <form action="#" method="POST" style="display:flex;flex-direction:column;gap:1rem;" onsubmit="event.preventDefault();alert('Thank you. Your requisition has been routed to our senior trading desk. A dealer will contact you within 15 minutes.');">
            <div class="form-group">
              <label for="cName">Full Name / Entity Name</label>
              <input type="text" id="cName" required placeholder="e.g. Al Hashimi Precious Metals LLC">
            </div>

            <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
              <div class="form-group">
                <label for="cEmail">Email Address</label>
                <input type="email" id="cEmail" required placeholder="trader@entity.com">
              </div>
              <div class="form-group">
                <label for="cPhone">Telephone / WhatsApp</label>
                <input type="tel" id="cPhone" required placeholder="+971 50 ...">
              </div>
            </div>

            <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
              <div class="form-group">
                <label for="cProduct">Interested Product</label>
                <select id="cProduct">
                  <option value="1kg-cast">1kg Gold Cast Bars 999.9</option>
                  <option value="tt-bars">Ten Tola Bars (TT Bars 999.0)</option>
                  <option value="minted">100g / 50g Minted CertiPacks</option>
                  <option value="coins">Simha Sovereign 1oz Coins</option>
                  <option value="1kg-995">1kg Gold Bullion Bar 995</option>
                  <option value="scrap">Scrap Gold / Doré Sale</option>
                </select>
              </div>
              <div class="form-group">
                <label for="cVol">Estimated Quantity</label>
                <input type="text" id="cVol" placeholder="e.g. 5 Kilograms / 10 TT Bars">
              </div>
            </div>

            <div class="form-group">
              <label for="cMsg">Special Instructions / Fulfillment Preference</label>
              <textarea id="cMsg" rows="3" placeholder="e.g. Depository vault allocation, DXB airport handoff, or Deira VIP lounge pickup."></textarea>
            </div>

            <button type="submit" class="btn btn-primary" style="width:100%;justify-content:center;margin-top:0.5rem;">
              Transmit Requisition to Trade Desk
            </button>
          </form>
        </div>

      </div>

    </div>
  </section>

{get_footer()}
"""

# ==============================================================================
# MAIN EXECUTOR
# ==============================================================================
if __name__ == "__main__":
    pages = [
        ("index.html", build_index_html),
        ("live-rates.html", build_live_rates_html),
        ("products.html", build_products_html),
        ("trading-desk.html", build_trading_desk_html),
        ("vault-custody.html", build_vault_custody_html),
        ("team.html", build_team_html),
        ("about.html", build_about_html),
        ("compliance.html", build_compliance_html),
        ("contact.html", build_contact_html),
    ]

    for filename, builder in pages:
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(builder())
        print(f"Generated: {filename}")

    print("\nAll 9 institutional multi-page HTML documents generated successfully!")
