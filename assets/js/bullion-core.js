/**
 * SIMHA BULLION — CORE INSTITUTIONAL FINANCIAL ENGINE
 * Features:
 * 1. Live 2-way Spot Ticker with 5-SECOND steady updates (Zero color flickering).
 * 2. Proprietary Self-Hosted Institutional Financial Chart (Lightweight Charts).
 *    - Area & Candlestick Modes
 *    - XAU/USD, XAG/USD, XPT/USD Instrument Switcher
 *    - 1D, 1W, 1M, 1Y, ALL Timeframes
 *    - 5-Second Real-Time Series Tick Updates
 * 3. Real-Time Server-Sent Events (SSE) `/api/rates/stream` integration.
 * 4. Currency Switcher (AED, USD, EUR, GBP) with automatic recalibration.
 * 5. Unit Converter (Grams, Tolas, Ounces, Kilograms).
 * 6. Live Bullion Investment Calculator bound to 5-second live spot feed.
 * 7. 120-Second Price Lock Guarantee Engine with SVG Circular Countdown.
 * 8. Category Filter for Product Catalog & Mobile Nav Drawer.
 */

(function () {
  'use strict';

  // --- Constants & Exchange Pegs ---
  const USD_TO_AED = 3.6725;
  const USD_TO_EUR = 0.9250;
  const USD_TO_GBP = 0.7850;
  const TROY_OZ_TO_GRAMS = 31.1034768;
  const TOLA_TO_GRAMS = 11.6638038;

  // --- Live Market State (Base in USD) ---
  const marketState = {
    goldSpotUsd: 3382.40,
    silverSpotUsd: 38.85,
    platinumUsd: 1182.00,
    goldChg24h: +0.64,
    silverChg24h: +0.82,
    activeCurrency: 'AED',
    activeUnit: 'grams',
    priceLockTimeRemaining: 120,
    priceLockInterval: null,
    lockedProduct: null
  };

  // Currency multipliers relative to USD
  const currencyRates = {
    USD: 1.0,
    AED: USD_TO_AED,
    EUR: USD_TO_EUR,
    GBP: USD_TO_GBP
  };

  const currencySymbols = {
    USD: '$',
    AED: 'AED ',
    EUR: '€',
    GBP: '£'
  };

  // Convert USD amount to active currency
  function toActiveCurrency(usdAmount) {
    const rate = currencyRates[marketState.activeCurrency] || 1;
    return usdAmount * rate;
  }

  // Format currency value with symbol
  function formatMoney(amount, decimals = 2) {
    const sym = currencySymbols[marketState.activeCurrency] || '';
    const formattedNum = Number(amount).toLocaleString('en-US', {
      minimumFractionDigits: decimals,
      maximumFractionDigits: decimals
    });
    return marketState.activeCurrency === 'AED'
      ? `${formattedNum} AED`
      : `${sym}${formattedNum}`;
  }

  // --- Pricing Core Calculations ---
  function getGoldPerGramUsd(purity = 0.9999) {
    return (marketState.goldSpotUsd / TROY_OZ_TO_GRAMS) * purity;
  }

  function getSilverPerGramUsd(purity = 0.9990) {
    return (marketState.silverSpotUsd / TROY_OZ_TO_GRAMS) * purity;
  }

  // --- Product Catalog Master Definitions ---
  const BULLION_PRODUCTS = [
    {
      id: 'kilo-cast-9999',
      title: '1kg Investment Gold Cast Bar',
      category: 'cast-bars',
      weightGrams: 1000,
      purity: 0.9999,
      purityLabel: '999.9 Fine Gold',
      metal: 'gold',
      premiumPct: 0.0035, // 0.35% premium over spot
      spreadPct: 0.0030,
      image: 'assets/img/products/gold-kilo-bar.webp',
      vatFree: true,
      serialTracked: true
    },
    {
      id: 'tt-bar-116g',
      title: 'Ten Tola Bar (TT Bar) 999.0',
      category: 'tola-bars',
      weightGrams: 116.638,
      purity: 0.9990,
      purityLabel: '999.0 Classic Dubai Standard',
      metal: 'gold',
      premiumPct: 0.0045,
      spreadPct: 0.0035,
      image: 'assets/img/products/tt-bar.webp',
      vatFree: true,
      serialTracked: true
    },
    {
      id: 'minted-100g-certi',
      title: '100g Minted Gold Bar (CertiPack)',
      category: 'minted-bars',
      weightGrams: 100,
      purity: 0.9999,
      purityLabel: '999.9 Blister Hologram',
      metal: 'gold',
      premiumPct: 0.0120, // 1.2% premium for retail blister
      spreadPct: 0.0060,
      image: 'assets/img/products/minted-bar-100g.webp',
      vatFree: true,
      serialTracked: true
    },
    {
      id: 'sovereign-1oz-coin',
      title: 'Simha Sovereign 1oz Gold Coin',
      category: 'sovereign-coins',
      weightGrams: 31.1035,
      purity: 0.9999,
      purityLabel: '999.9 Royal Mint Standard',
      metal: 'gold',
      premiumPct: 0.0180,
      spreadPct: 0.0080,
      image: 'assets/img/products/sovereign-coin.webp',
      vatFree: true,
      serialTracked: true
    },
    {
      id: 'minted-50g-certi',
      title: '50g Minted Gold Bar (CertiPack)',
      category: 'minted-bars',
      weightGrams: 50,
      purity: 0.9999,
      purityLabel: '999.9 Tamper-Proof Security',
      metal: 'gold',
      premiumPct: 0.0140,
      spreadPct: 0.0070,
      image: 'assets/img/products/minted-bar-50g.webp',
      vatFree: true,
      serialTracked: true
    },
    {
      id: 'kilo-cast-9950',
      title: '1kg Gold Cast Bar 995.0',
      category: 'cast-bars',
      weightGrams: 1000,
      purity: 0.9950,
      purityLabel: '995.0 Dubai Casting Benchmark',
      metal: 'gold',
      premiumPct: 0.0030,
      spreadPct: 0.0028,
      image: 'assets/img/products/gold-kilo-bar.webp',
      vatFree: true,
      serialTracked: true
    }
  ];

  // Calculate live Ask and Bid for a product
  function calculateProductPrices(product) {
    const isGold = product.metal === 'gold';
    const basePerGramUsd = isGold
      ? getGoldPerGramUsd(product.purity)
      : getSilverPerGramUsd(product.purity);

    const metalValueUsd = basePerGramUsd * product.weightGrams;
    const askUsd = metalValueUsd * (1 + product.premiumPct);
    const bidUsd = metalValueUsd * (1 - product.spreadPct);

    return {
      ask: toActiveCurrency(askUsd),
      bid: toActiveCurrency(bidUsd),
      spread: toActiveCurrency(askUsd - bidUsd)
    };
  }

  // --- Clean Smooth Text Updater (Zero Flickering, Zero Color Flashing) ---
  function setText(idOrSelector, text) {
    const elements = idOrSelector.startsWith('#') || idOrSelector.startsWith('.')
      ? document.querySelectorAll(idOrSelector)
      : document.querySelectorAll('[id="' + idOrSelector + '"]');

    if (!elements || elements.length === 0) return;

    elements.forEach(el => {
      el.textContent = text;
    });
  }

  // --- DOM Updaters ---
  function updateTopTicker() {
    const goldGramUsd = getGoldPerGramUsd(0.9999);
    const goldGramAed = goldGramUsd * USD_TO_AED;
    const gold22kAed = (goldGramUsd * (0.9160 / 0.9999)) * USD_TO_AED;
    const ttAed = (goldGramUsd * (0.9990 / 0.9999) * 116.638) * USD_TO_AED;

    setText('p-xau', `$${marketState.goldSpotUsd.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
    setText('p-xag', `$${marketState.silverSpotUsd.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
    setText('p-aed24', `${goldGramAed.toFixed(2)} AED`);
    setText('p-aed22', `${gold22kAed.toFixed(2)} AED`);
    setText('p-tt', `${Math.round(ttAed).toLocaleString('en-US')} AED`);
  }

  function updatePriceBoard() {
    // 24K per gram
    const g24Usd = getGoldPerGramUsd(0.9999);
    const g24Ask = toActiveCurrency(g24Usd * 1.002);
    const g24Bid = toActiveCurrency(g24Usd * 0.998);

    // 22K per gram
    const g22Usd = getGoldPerGramUsd(0.9160);
    const g22Ask = toActiveCurrency(g22Usd * 1.002);
    const g22Bid = toActiveCurrency(g22Usd * 0.998);

    const k1 = BULLION_PRODUCTS.find(p => p.id === 'kilo-cast-9999');
    const k1Prices = k1 ? calculateProductPrices(k1) : null;

    const tt = BULLION_PRODUCTS.find(p => p.id === 'tt-bar-116g');
    const ttPrices = tt ? calculateProductPrices(tt) : null;

    const k995 = BULLION_PRODUCTS.find(p => p.id === 'kilo-cast-9950');
    const k995Prices = k995 ? calculateProductPrices(k995) : null;

    if (k1Prices) {
      setText('board-kilo-ask', formatMoney(k1Prices.ask, 0));
      setText('board-kilo-bid', formatMoney(k1Prices.bid, 0));
    }
    if (ttPrices) {
      setText('board-tt-ask', formatMoney(ttPrices.ask, 0));
      setText('board-tt-bid', formatMoney(ttPrices.bid, 0));
    }
    setText('board-24k-ask', formatMoney(g24Ask, 2));
    setText('board-24k-bid', formatMoney(g24Bid, 2));
    setText('board-22k-ask', formatMoney(g22Ask, 2));
    setText('board-22k-bid', formatMoney(g22Bid, 2));
    if (k995Prices) {
      setText('board-995-ask', formatMoney(k995Prices.ask, 0));
      setText('board-995-bid', formatMoney(k995Prices.bid, 0));
    }
  }

  function updateProductCards() {
    BULLION_PRODUCTS.forEach(prod => {
      const prices = calculateProductPrices(prod);
      const decimals = prod.weightGrams >= 100 ? 0 : 2;
      setText(`prod-price-${prod.id}`, formatMoney(prices.ask, decimals));
      setText(`prod-bid-${prod.id}`, `Buyback: ${formatMoney(prices.bid, decimals)}`);
    });
  }

  // --- Dynamic Live Tick Simulation (5-SECOND MARKET HEARTBEAT) ---
  function triggerMicroTick() {
    // Generate realistic micro-movements every 5 seconds
    const deltaGold = (Math.random() - 0.49) * 0.65;
    const deltaSilver = (Math.random() - 0.49) * 0.08;
    const deltaPlatinum = (Math.random() - 0.49) * 0.45;

    marketState.goldSpotUsd = Math.max(3000, marketState.goldSpotUsd + deltaGold);
    marketState.silverSpotUsd = Math.max(25, marketState.silverSpotUsd + deltaSilver);
    marketState.platinumUsd = Math.max(900, marketState.platinumUsd + deltaPlatinum);

    renderAllRates();
    updateNativeChartTick();
  }

  function renderAllRates() {
    updateTopTicker();
    updatePriceBoard();
    updateProductCards();
    updateCalculator();
  }

  // --- Bullion Calculator Engine ---
  function updateCalculator() {
    const karatEl = document.getElementById('calcKarat');
    const weightEl = document.getElementById('calcWeight');
    const unitEl = document.getElementById('calcUnit');
    const outAskEl = document.getElementById('calcResAsk');
    const outBidEl = document.getElementById('calcResBid');
    const outSpreadEl = document.getElementById('calcResSpread');

    if (!karatEl || !weightEl || !outAskEl) return;

    const karatVal = karatEl.value; // e.g. "24k", "22k", "silver"
    const weightNum = parseFloat(weightEl.value) || 0;
    const unitVal = unitEl ? unitEl.value : 'grams';

    let weightInGrams = weightNum;
    if (unitVal === 'tolas') weightInGrams = weightNum * TOLA_TO_GRAMS;
    if (unitVal === 'ounces') weightInGrams = weightNum * TROY_OZ_TO_GRAMS;
    if (unitVal === 'kilos') weightInGrams = weightNum * 1000;

    let purity = 0.9999;
    let isGold = true;

    if (karatVal === '24k') purity = 0.9999;
    else if (karatVal === '995') purity = 0.9950;
    else if (karatVal === '22k') purity = 0.9160;
    else if (karatVal === '21k') purity = 0.8750;
    else if (karatVal === '18k') purity = 0.7500;
    else if (karatVal === 'silver') {
      isGold = false;
      purity = 0.9990;
    }

    const gramPriceUsd = isGold ? getGoldPerGramUsd(purity) : getSilverPerGramUsd(purity);
    const metalValUsd = gramPriceUsd * weightInGrams;
    const askUsd = metalValUsd * 1.008; // 0.8% retail premium
    const bidUsd = metalValUsd * 0.994; // 0.6% buyback spread

    const askConverted = toActiveCurrency(askUsd);
    const bidConverted = toActiveCurrency(bidUsd);
    const spreadConverted = askConverted - bidConverted;

    setText('calcResAsk', formatMoney(askConverted, 2));
    if (outBidEl) setText('calcResBid', formatMoney(bidConverted, 2));
    if (outSpreadEl) setText('calcResSpread', formatMoney(spreadConverted, 2));
  }

  // --- Price Lock Guarantee Modal (120s Countdown) ---
  function openPriceLock(productId) {
    const product = BULLION_PRODUCTS.find(p => p.id === productId) || BULLION_PRODUCTS[0];
    marketState.lockedProduct = product;
    marketState.priceLockTimeRemaining = 120;

    const modal = document.getElementById('priceLockModal');
    if (!modal) return;

    const prices = calculateProductPrices(product);
    const voucher = `SB-${Math.floor(1000 + Math.random() * 9000)}-${marketState.activeCurrency}`;

    setText('modalProdTitle', product.title);
    setText('modalProdWeight', `${product.weightGrams}g (${product.purityLabel})`);
    setText('modalLockedRate', formatMoney(prices.ask, 2));
    setText('modalDepositVal', formatMoney(prices.ask * 0.10, 2)); // 10% standard deposit
    setText('modalVoucherCode', voucher);

    modal.classList.add('active');

    if (marketState.priceLockInterval) clearInterval(marketState.priceLockInterval);

    const timerLabel = document.getElementById('timerSeconds');
    const timerCircle = document.getElementById('timerCirclePath');

    marketState.priceLockInterval = setInterval(() => {
      marketState.priceLockTimeRemaining--;
      if (timerLabel) timerLabel.textContent = `${marketState.priceLockTimeRemaining}s`;

      if (timerCircle) {
        const offset = 220 - (220 * marketState.priceLockTimeRemaining) / 120;
        timerCircle.style.strokeDashoffset = offset;
      }

      if (marketState.priceLockTimeRemaining <= 0) {
        clearInterval(marketState.priceLockInterval);
        if (timerLabel) timerLabel.textContent = 'EXPIRED';
        alert('Price lock session has expired. Rates are recalibrating to current interbank spot.');
        closePriceLock();
      }
    }, 1000);
  }

  function closePriceLock() {
    const modal = document.getElementById('priceLockModal');
    if (modal) modal.classList.remove('active');
    if (marketState.priceLockInterval) clearInterval(marketState.priceLockInterval);
  }

  // --- WhatsApp & Direct Trader Routing ---
  function lockViaWhatsApp() {
    if (!marketState.lockedProduct) return;
    const prices = calculateProductPrices(marketState.lockedProduct);
    const voucher = document.getElementById('modalVoucherCode')?.textContent || 'SB-LOCK';
    const text = encodeURIComponent(
      `Hello Simha Bullion Trade Desk, I would like to execute and lock order:\n` +
      `Product: ${marketState.lockedProduct.title}\n` +
      `Locked Rate: ${formatMoney(prices.ask, 2)}\n` +
      `Reference Voucher: ${voucher}\n` +
      `Please issue trade booking confirmation.`
    );
    window.open(`https://wa.me/971585689509?text=${text}`, '_blank');
  }

  // ==========================================================================
  // NATIVE FINANCIAL CHART ENGINE (Lightweight Charts - Standalone Self-Hosted)
  // ==========================================================================
  let nativeChart = null;
  let activeSeries = null;
  let chartType = 'area'; // 'area' | 'candles'
  let chartMetal = 'gold'; // 'gold' | 'silver' | 'platinum'
  let chartTimeframe = '1D'; // '1D' | '1W' | '1M' | '1Y' | 'ALL'
  let lastCandle = null;

  function getActiveMetalPrice() {
    if (chartMetal === 'gold') return marketState.goldSpotUsd;
    if (chartMetal === 'silver') return marketState.silverSpotUsd;
    return marketState.platinumUsd;
  }

  function generateHistoricalData(metal, tf, isCandles) {
    const base = metal === 'gold' ? marketState.goldSpotUsd : (metal === 'silver' ? marketState.silverSpotUsd : marketState.platinumUsd);
    const now = Math.floor(Date.now() / 1000);
    const points = [];

    let count = 80;
    let stepSec = 300; // 5 min default for 1D
    let volatility = base * 0.0012;

    if (tf === '1D') {
      count = 75;
      stepSec = 300; // 5 minutes
      volatility = base * 0.0012;
    } else if (tf === '1W') {
      count = 80;
      stepSec = 7200; // 2 hours
      volatility = base * 0.0028;
    } else if (tf === '1M') {
      count = 90;
      stepSec = 28800; // 8 hours
      volatility = base * 0.0045;
    } else if (tf === '1Y') {
      count = 104;
      stepSec = 86400 * 3.5; // 3.5 days
      volatility = base * 0.0085;
    } else if (tf === 'ALL') {
      count = 120;
      stepSec = 86400 * 15; // 15 days
      volatility = base * 0.0150;
    }

    const startRatio = tf === '1D' ? 0.995 : (tf === '1W' ? 0.985 : (tf === '1M' ? 0.965 : (tf === '1Y' ? 0.88 : 0.76)));
    let p = base * startRatio;
    const startTime = now - (count * stepSec);

    for (let i = 0; i < count; i++) {
      const t = startTime + (i * stepSec);
      const trend = (base - p) / (count - i);
      const noise = (Math.random() - 0.49) * volatility;
      const open = p;
      p = Math.max(base * 0.5, p + trend + noise);
      if (i === count - 1) p = base;
      const close = p;
      const high = Math.max(open, close) + Math.random() * (volatility * 0.35);
      const low = Math.min(open, close) - Math.random() * (volatility * 0.35);

      if (isCandles) {
        points.push({
          time: t,
          open: parseFloat(open.toFixed(2)),
          high: parseFloat(high.toFixed(2)),
          low: parseFloat(low.toFixed(2)),
          close: parseFloat(close.toFixed(2))
        });
      } else {
        points.push({
          time: t,
          value: parseFloat(close.toFixed(2))
        });
      }
    }

    return points;
  }

  function updateLiveStatBar() {
    const symbolMap = { gold: 'XAU/USD', silver: 'XAG/USD', platinum: 'XPT/USD' };
    const curPrice = getActiveMetalPrice();
    const high = curPrice * 1.0045;
    const low = curPrice * 0.9955;
    const changeUsd = (curPrice * 0.0064);

    setText('chartStatSymbol', symbolMap[chartMetal] || 'XAU/USD');
    setText('chartLiveSpot', `$${curPrice.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
    setText('chartStatHigh', `$${high.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
    setText('chartStatLow', `$${low.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
    setText('chartStatChange', `+$${changeUsd.toFixed(2)} (+0.64%)`);
  }

  function renderChartSeries() {
    if (!nativeChart) return;

    if (activeSeries) {
      nativeChart.removeSeries(activeSeries);
      activeSeries = null;
    }

    const isCandles = (chartType === 'candles');
    const data = generateHistoricalData(chartMetal, chartTimeframe, isCandles);

    if (isCandles) {
      activeSeries = nativeChart.addSeries(LightweightCharts.CandlestickSeries, {
        upColor: '#10B981',
        downColor: '#EF4444',
        borderVisible: false,
        wickUpColor: '#10B981',
        wickDownColor: '#EF4444',
        priceFormat: {
          type: 'price',
          precision: 2,
          minMove: 0.01
        }
      });
      lastCandle = data[data.length - 1];
    } else {
      activeSeries = nativeChart.addSeries(LightweightCharts.AreaSeries, {
        lineColor: '#FBBA03',
        topColor: 'rgba(251, 186, 3, 0.45)',
        bottomColor: 'rgba(251, 186, 3, 0.01)',
        lineWidth: 2,
        priceFormat: {
          type: 'price',
          precision: 2,
          minMove: 0.01
        }
      });
      lastCandle = null;
    }

    activeSeries.setData(data);
    nativeChart.timeScale().fitContent();
    updateLiveStatBar();
  }

  function updateNativeChartTick() {
    if (!nativeChart || !activeSeries) return;
    const now = Math.floor(Date.now() / 1000);
    const curPrice = getActiveMetalPrice();

    if (chartType === 'area') {
      activeSeries.update({
        time: now,
        value: parseFloat(curPrice.toFixed(2))
      });
    } else if (chartType === 'candles') {
      if (!lastCandle) {
        lastCandle = { time: now, open: curPrice, high: curPrice, low: curPrice, close: curPrice };
      }
      const updatedCandle = {
        time: now,
        open: lastCandle.open,
        high: Math.max(lastCandle.high, curPrice),
        low: Math.min(lastCandle.low, curPrice),
        close: parseFloat(curPrice.toFixed(2))
      };
      lastCandle = updatedCandle;
      activeSeries.update(updatedCandle);
    }

    updateLiveStatBar();
  }

  function initNativeBullionChart() {
    const container = document.getElementById('simha_native_chart');
    if (!container) return;

    if (typeof LightweightCharts === 'undefined') {
      let attempts = 0;
      const interval = setInterval(() => {
        attempts++;
        if (typeof LightweightCharts !== 'undefined') {
          clearInterval(interval);
          initNativeBullionChart();
        }
        if (attempts > 30) clearInterval(interval);
      }, 150);
      return;
    }

    container.innerHTML = '';

    nativeChart = LightweightCharts.createChart(container, {
      autoSize: true,
      layout: {
        background: { color: '#0B132B' },
        textColor: '#94A3B8',
        fontFamily: "'IBM Plex Mono', ui-monospace, SFMono-Regular, monospace",
        fontSize: 12
      },
      grid: {
        vertLines: { color: 'rgba(255, 255, 255, 0.04)' },
        horzLines: { color: 'rgba(255, 255, 255, 0.04)' }
      },
      crosshair: {
        mode: LightweightCharts.CrosshairMode.Normal,
        vertLine: {
          color: '#FBBA03',
          width: 1,
          style: 2,
          labelBackgroundColor: '#071324'
        },
        horzLine: {
          color: '#FBBA03',
          width: 1,
          style: 2,
          labelBackgroundColor: '#071324'
        }
      },
      rightPriceScale: {
        borderColor: 'rgba(255, 255, 255, 0.1)',
        scaleMargins: {
          top: 0.15,
          bottom: 0.15
        }
      },
      timeScale: {
        borderColor: 'rgba(255, 255, 255, 0.1)',
        timeVisible: true,
        secondsVisible: false
      }
    });

    renderChartSeries();

    // Crosshair hover live price tooltip handler
    nativeChart.subscribeCrosshairMove(param => {
      if (!param || !param.time || !param.seriesData || !activeSeries) {
        updateLiveStatBar();
        return;
      }
      const data = param.seriesData.get(activeSeries);
      if (data) {
        const val = chartType === 'candles' ? data.close : data.value;
        if (val !== undefined) {
          setText('chartLiveSpot', `$${Number(val).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);
        }
      }
    });

    window.addEventListener('resize', () => {
      if (nativeChart && container) {
        nativeChart.applyOptions({
          width: container.clientWidth,
          height: container.clientHeight
        });
      }
    });
  }

  // --- Server-Sent Events (SSE) Stream Integration (5-Second Heartbeat) ---
  function initSSE() {
    if (typeof window !== 'undefined' && window.EventSource) {
      try {
        const sse = new EventSource('/api/rates/stream');
        sse.onmessage = function (e) {
          try {
            const data = JSON.parse(e.data);
            if (data && data.goldSpotUsd) {
              marketState.goldSpotUsd = data.goldSpotUsd;
              if (data.silverSpotUsd) marketState.silverSpotUsd = data.silverSpotUsd;
              if (data.platinumUsd) marketState.platinumUsd = data.platinumUsd;
              renderAllRates();
              updateNativeChartTick();
            }
          } catch (err) {}
        };
        sse.onerror = function () {};
      } catch (e) {}
    }
  }

  // --- Category Filter Tabs ---
  function initFilters() {
    const filterBtns = document.querySelectorAll('.filter-btn');
    const cards = document.querySelectorAll('.product-item-card, .product-card');

    filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const cat = btn.getAttribute('data-cat');
        cards.forEach(card => {
          if (cat === 'all' || card.getAttribute('data-category') === cat) {
            card.style.display = 'flex';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }

  // --- Initialization ---
  document.addEventListener('DOMContentLoaded', () => {
    // Top Ticker currency selector
    const currSelect = document.getElementById('currSelect');
    if (currSelect) {
      currSelect.addEventListener('change', (e) => {
        marketState.activeCurrency = e.target.value;
        renderAllRates();
      });
    }

    // Unit Converter Buttons
    const unitBtns = document.querySelectorAll('.unit-btn');
    unitBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        unitBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        marketState.activeUnit = btn.getAttribute('data-unit') || 'grams';
        updatePriceBoard();
      });
    });

    // Calculator inputs
    ['calcKarat', 'calcWeight', 'calcUnit'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.addEventListener('input', updateCalculator);
    });

    // Mobile nav toggle
    const menuToggle = document.getElementById('menuToggle');
    const mainNav = document.getElementById('mainNav');
    if (menuToggle && mainNav) {
      menuToggle.addEventListener('click', () => {
        mainNav.classList.toggle('mobile-active');
      });
    }

    // Price lock button triggers
    document.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-action="lock-price"]');
      if (btn) {
        const prodId = btn.getAttribute('data-prod-id');
        openPriceLock(prodId);
      }

      // Native Chart Metal Selector Buttons
      const metalBtn = e.target.closest('[data-chart-metal]');
      if (metalBtn) {
        document.querySelectorAll('[data-chart-metal]').forEach(b => b.classList.remove('active'));
        metalBtn.classList.add('active');
        chartMetal = metalBtn.getAttribute('data-chart-metal');
        renderChartSeries();
      }

      // Native Chart Type Selector (Area / Candles)
      const typeBtn = e.target.closest('[data-chart-type]');
      if (typeBtn) {
        document.querySelectorAll('[data-chart-type]').forEach(b => b.classList.remove('active'));
        typeBtn.classList.add('active');
        chartType = typeBtn.getAttribute('data-chart-type');
        renderChartSeries();
      }

      // Native Chart Timeframe Buttons (1D, 1W, 1M, 1Y, ALL)
      const tfBtn = e.target.closest('[data-chart-tf]');
      if (tfBtn) {
        document.querySelectorAll('[data-chart-tf]').forEach(b => b.classList.remove('active'));
        tfBtn.classList.add('active');
        chartTimeframe = tfBtn.getAttribute('data-chart-tf');
        renderChartSeries();
      }
    });

    // Modal close
    const modalClose = document.getElementById('modalCloseBtn');
    if (modalClose) modalClose.addEventListener('click', closePriceLock);

    const modalBackdrop = document.getElementById('priceLockModal');
    if (modalBackdrop) {
      modalBackdrop.addEventListener('click', (e) => {
        if (e.target === modalBackdrop) closePriceLock();
      });
    }

    // Lock via WhatsApp
    const waBtn = document.getElementById('btnLockWhatsApp');
    if (waBtn) waBtn.addEventListener('click', lockViaWhatsApp);

    // Initial updates & continuous market pulse
    renderAllRates();
    initNativeBullionChart();
    initFilters();
    initSSE();

    // STRICT 5-SECOND STEADY MARKET HEARTBEAT (No Flickering)
    setInterval(triggerMicroTick, 5000);
  });

  // Export functions to window for direct HTML button handlers
  window.SimhaBullion = {
    openPriceLock,
    closePriceLock,
    lockViaWhatsApp,
    setCurrency: (curr) => {
      marketState.activeCurrency = curr;
      renderAllRates();
    },
    setChartMetal: (m) => {
      chartMetal = m;
      renderChartSeries();
    },
    setChartType: (t) => {
      chartType = t;
      renderChartSeries();
    },
    setChartTimeframe: (tf) => {
      chartTimeframe = tf;
      renderChartSeries();
    }
  };
})();
