from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)



# 🎯 HTML UI
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Forex Signal Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --bg-page:    #0d1117;
    --bg-card:    #161b22;
    --bg-input:   #0d1117;
    --bg-hover:   #1c2330;
    --border:     #30363d;
    --border-focus: #3b82f6;
    --text-primary:   #e6edf3;
    --text-secondary: #8b949e;
    --text-label:     #c9d1d9;
    --accent:     #22c55e;
    --accent-glow: rgba(34, 197, 94, 0.18);
    --accent-hover: #16a34a;
    --sell-color: #ef4444;
    --sell-glow:  rgba(239, 68, 68, 0.15);
    --radius-sm:  6px;
    --radius-md:  10px;
    --radius-lg:  14px;
  }

  body {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    background: var(--bg-page);
    color: var(--text-primary);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2rem 1rem;
  }

  .shell {
    width: 100%;
    max-width: 520px;
  }

  .brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1.75rem;
  }
  .brand-icon {
    width: 32px;
    height: 32px;
    background: var(--accent);
    border-radius: var(--radius-sm);
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .brand-icon svg { display: block; }
  .brand-name {
    font-size: 15px;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: -0.01em;
  }
  .brand-sub {
    font-size: 12px;
    color: var(--text-secondary);
    margin-top: 1px;
  }

  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 2rem;
  }

  .card-header {
    margin-bottom: 1.75rem;
    padding-bottom: 1.25rem;
    border-bottom: 1px solid var(--border);
  }
  .card-title {
    font-size: 17px;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: -0.02em;
  }
  .card-desc {
    font-size: 13px;
    color: var(--text-secondary);
    margin-top: 4px;
  }

  .form-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
  }
  .form-grid .full { grid-column: 1 / -1; }

  .field { display: flex; flex-direction: column; gap: 6px; }
  .field label {
    font-size: 12px;
    font-weight: 500;
    color: var(--text-label);
    letter-spacing: 0.03em;
    text-transform: uppercase;
  }
  .field label span {
    color: var(--text-secondary);
    font-weight: 400;
    text-transform: none;
    letter-spacing: 0;
    font-size: 11px;
    margin-left: 4px;
  }

  input[type="text"],
  input[type="number"],
  select,
  textarea {
    width: 100%;
    background: var(--bg-input);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    color: var(--text-primary);
    font-family: inherit;
    font-size: 14px;
    padding: 9px 12px;
    outline: none;
    transition: border-color 0.15s, box-shadow 0.15s;
    appearance: none;
    -webkit-appearance: none;
  }
  input[type="text"]::placeholder,
  input[type="number"]::placeholder,
  textarea::placeholder { color: var(--text-secondary); opacity: 0.7; }
  input:focus, select:focus, textarea:focus {
    border-color: var(--border-focus);
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
  }
  input:hover:not(:focus), select:hover:not(:focus), textarea:hover:not(:focus) {
    border-color: #484f58;
  }

  .select-wrap { position: relative; }
  .select-wrap select { padding-right: 32px; cursor: pointer; }
  .select-wrap::after {
    content: '';
    position: absolute;
    right: 11px;
    top: 50%;
    transform: translateY(-50%);
    width: 0;
    height: 0;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid var(--text-secondary);
    pointer-events: none;
  }
  select option { background: #1c2330; }

  textarea { resize: vertical; min-height: 80px; line-height: 1.5; }

  .signal-row {
    display: flex;
    gap: 0;
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    overflow: hidden;
  }
  .signal-row input[type="radio"] { display: none; }
  .signal-row label {
    flex: 1;
    text-align: center;
    padding: 9px 0;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.06em;
    cursor: pointer;
    color: var(--text-secondary);
    background: var(--bg-input);
    transition: background 0.15s, color 0.15s;
    text-transform: uppercase;
    user-select: none;
  }
  .signal-row label:first-of-type { border-right: 1px solid var(--border); }

  #buy:checked ~ label[for="buy"] {
    background: var(--accent-glow);
    color: var(--accent);
  }
  #sell:checked ~ label[for="sell"] {
    background: var(--sell-glow);
    color: var(--sell-color);
  }

  .divider {
    height: 1px;
    background: var(--border);
    margin: 1.5rem 0;
  }

  .check-row {
    display: flex;
    align-items: center;
    gap: 10px;
    cursor: pointer;
    user-select: none;
  }
  .check-row input[type="checkbox"] {
    width: 16px;
    height: 16px;
    min-width: 16px;
    border: 1px solid var(--border);
    border-radius: 4px;
    background: var(--bg-input);
    appearance: none;
    -webkit-appearance: none;
    cursor: pointer;
    position: relative;
    transition: background 0.15s, border-color 0.15s;
  }
  .check-row input[type="checkbox"]:checked {
    background: var(--border-focus);
    border-color: var(--border-focus);
  }
  .check-row input[type="checkbox"]:checked::after {
    content: '';
    position: absolute;
    left: 4px;
    top: 1px;
    width: 5px;
    height: 9px;
    border: 2px solid #fff;
    border-top: none;
    border-left: none;
    transform: rotate(45deg);
  }
  .check-row span {
    font-size: 13px;
    color: var(--text-secondary);
  }
  .check-row span strong {
    color: var(--text-primary);
    font-weight: 500;
  }

  .footer-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 1.5rem;
    gap: 1rem;
  }

  .btn-generate {
    flex: 1;
    background: var(--accent);
    color: #fff;
    border: none;
    border-radius: var(--radius-sm);
    font-family: inherit;
    font-size: 14px;
    font-weight: 600;
    padding: 11px 20px;
    cursor: pointer;
    letter-spacing: 0.01em;
    transition: background 0.15s, transform 0.1s, box-shadow 0.15s;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
  }
  .btn-generate:hover {
    background: var(--accent-hover);
    box-shadow: 0 0 16px var(--accent-glow);
  }
  .btn-generate:active { transform: scale(0.98); }

  .btn-reset {
    background: transparent;
    color: var(--text-secondary);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    font-family: inherit;
    font-size: 13px;
    font-weight: 500;
    padding: 11px 16px;
    cursor: pointer;
    transition: border-color 0.15s, color 0.15s;
  }
  .btn-reset:hover { border-color: #484f58; color: var(--text-primary); }

  .toast {
    position: fixed;
    bottom: 1.5rem;
    right: 1.5rem;
    background: #1c2330;
    border: 1px solid var(--accent);
    color: var(--accent);
    font-size: 13px;
    font-weight: 500;
    padding: 10px 16px;
    border-radius: var(--radius-md);
    opacity: 0;
    transform: translateY(8px);
    transition: opacity 0.2s, transform 0.2s;
    pointer-events: none;
    z-index: 100;
  }
  .toast.show { opacity: 1; transform: translateY(0); }

  @media (max-width: 480px) {
    .form-grid { grid-template-columns: 1fr; }
    .form-grid .full { grid-column: 1; }
    .card { padding: 1.5rem; }
  }
</style>
</head>
<body>

<div class="shell">

  <div class="brand">
    <div class="brand-icon">
      <svg width="18" height="18" viewBox="0 0 18 18" fill="none" xmlns="http://www.w3.org/2000/svg">
        <polyline points="2,13 6,8 10,10 16,4" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
        <polyline points="13,4 16,4 16,7" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      </svg>
    </div>
    <div>
      <div class="brand-name">SignalDesk</div>
      <div class="brand-sub">Forex Signal Generator</div>
    </div>
  </div>

  <div class="card">
    <div class="card-header">
      <div class="card-title">New Signal</div>
      <div class="card-desc">Fill in the trade parameters to generate a formatted signal.</div>
    </div>

    <form method="POST">
      <div class="form-grid">

        <div class="field full">
          <label for="pair">Currency Pair</label>
          <input type="text" id="pair" name="pair" placeholder="e.g. EUR/USD, GBP/JPY" autocomplete="off" />
        </div>

        <div class="field full">
          <label>Signal Type</label>
          <div class="signal-row">
            <input type="radio" name="signal" id="buy" value="BUY" checked />
            <input type="radio" name="signal" id="sell" value="SELL" />
            <label for="buy">Buy</label>
            <label for="sell">Sell</label>
          </div>
        </div>

        <div class="field">
          <label for="entry">Entry Price</label>
          <input type="number" id="entry" name="entry" placeholder="0.00000" step="any" />
        </div>

        <div class="field">
          <label for="sl">Stop Loss</label>
          <input type="number" id="sl" name="sl" placeholder="0.00000" step="any" />
        </div>

        <div class="field full">
          <label for="tp">Take Profit</label>
          <input type="number" id="tp" name="tp" placeholder="0.00000" step="any" />
        </div>

        <div class="field full">
          <label for="notes">Notes <span>optional</span></label>
          <textarea id="notes" name="notes" placeholder="Add context, confluence, or market conditions…"></textarea>
        </div>

      </div>

      <div class="divider"></div>

      <label class="check-row">
        <input type="checkbox" id="correction" name="correction" />
        <span><strong>This is a correction</strong> — update to a previously sent signal</span>
      </label>

      <div class="footer-row">
        <button type="button" class="btn-reset" id="resetBtn">Clear</button>
        <button type="submit" class="btn-generate" id="genBtn">
          <svg width="15" height="15" viewBox="0 0 15 15" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M7.5 1v13M1 7.5h13" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
          </svg>
          Generate Signal
        </button>
      </div>
    </form>
  </div>

</div>

<div class="toast" id="toast">Signal generated successfully</div>

<script>
  const form = document.getElementById('signalForm');
  const toast = document.getElementById('toast');
  const resetBtn = document.getElementById('resetBtn');

  
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 2800);
  });

  resetBtn.addEventListener('click', function() {
    form.reset();
    document.getElementById('buy').checked = true;
  });
</script>

</body>
</html>
"""
RESULT_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Generated Signal</title>
    <style>
        body {
            background: #0d1117;
            color: #e6edf3;
            font-family: Arial;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .card {
            background: #161b22;
            padding: 25px;
            border-radius: 12px;
            max-width: 500px;
            width: 100%;
        }

        pre {
            background: #0d1117;
            padding: 15px;
            border-radius: 8px;
            white-space: pre-wrap;
            font-size: 14px;
        }

        .actions {
            margin-top: 15px;
            display: flex;
            gap: 10px;
        }

        button {
            flex: 1;
            padding: 10px;
            border-radius: 8px;
            border: none;
            cursor: pointer;
        }

        .copy {
            background: #3b82f6;
            color: white;
        }

        .back {
            background: #22c55e;
            color: white;
        }
    </style>
</head>
<body>

<div class="card">
    <h3>📊 Generated Signal</h3>

    <pre id="signal">{{signal}}</pre>

    <div class="actions">
        <button class="copy" onclick="copyText()">Copy</button>
        <button class="back" onclick="window.location.href='/'">New Signal</button>
    </div>
</div>

<script>
function copyText() {
    const text = document.getElementById("signal").innerText;
    navigator.clipboard.writeText(text);
    alert("Copied!");
}
</script>

</body>
</html>
"""

def generate_signal(data, is_correction):
    # ✅ VALIDATION FIRST
    if not data["pair"] or not data["entry"] or not data["sl"] or not data["tp"]:
        return "❌ Please fill all required fields"

    pair = data["pair"].upper()
    signal_type = data["type"].upper()
    entry = data["entry"]
    sl = data["sl"]
    tp = data["tp"]
    notes = data["notes"]

    # 🎯 Base message
    message = f"""📊 {pair} {signal_type}

Entry: {entry}
Stop Loss: {sl}
Take Profit: {tp}
"""

    if notes.strip():
        message += f"\n📝 Notes:\n{notes}\n"

    if is_correction:
        message = f"""🚨 CORRECTION 🚨
    Previous signal is now invalid

    {message}
    """

    message += "\n⚠️ This is not financial advice\n⚠️ Use proper risk management"

    return message
def send_to_telegram(message):
    BOT_TOKEN ="8524529099:AAHxOBxDs3uNquAvIooPcxaVhYzx8ulsThU"

    CHAT_IDS = ["-1003292066108"]

    url =f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    for chat_id in CHAT_IDS:
        data = {
            "chat_id": chat_id,
            "text": message
        }
        requests.post(url, data=data)
# 🌐 Route
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = {
            "pair": request.form["pair"],
            "type": request.form["signal"],
            "entry": request.form["entry"],
            "sl": request.form["sl"],
            "tp": request.form["tp"],
            "notes": request.form["notes"]
        }

        is_correction = request.form.get("correction")

        message = generate_signal(data, is_correction)
        send_to_telegram(message)

        return render_template_string(RESULT_HTML, signal=message)

    return render_template_string(HTML)


# ▶️ Run app
if __name__ == "__main__":
    app.run(debug=True)