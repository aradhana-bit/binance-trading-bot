import os
from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Binance Futures Testnet Bot</title><style>*{box-sizing:border-box}body{margin:0;background:#0b0e11;color:#f0f3f6;font:16px/1.55 Inter,system-ui,sans-serif}.wrap{max-width:980px;margin:0 auto;padding:48px 22px}.hero{padding:34px;border-radius:22px;background:linear-gradient(135deg,#252b33,#3b3218);border:1px solid #f0b90b55}h1{font-size:clamp(2rem,5vw,3.4rem);line-height:1.1;margin:0 0 12px}.muted{color:#c2c8d0}.tag{display:inline-block;background:#f0b90b;color:#171717;border-radius:30px;padding:5px 12px;font-size:13px;font-weight:700}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:22px}.card{background:#171b20;border:1px solid #30363d;border-radius:16px;padding:20px}label{display:block;margin:12px 0 5px;color:#cbd5e1}input,select{width:100%;padding:12px;border-radius:9px;border:1px solid #414852;background:#0e1116;color:white}button{margin-top:18px;padding:13px 20px;border:0;border-radius:9px;background:#f0b90b;color:#111;font-weight:800;cursor:pointer}button:disabled{opacity:.5}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#090b0e;padding:16px;border-radius:10px;color:#dce6f1}.warning{border-left:4px solid #f0b90b;padding:12px 16px;background:#f0b90b12;color:#e7d8a6}.small{font-size:13px;color:#9ca3af}a{color:#f0b90b}</style></head><body><main class="wrap"><section class="hero"><span class="tag">BINANCE FUTURES TESTNET ONLY</span><h1>Trading Bot Control Panel</h1><p class="muted">A web interface for the repository's Python order workflow. Testnet credentials are required for actual test orders; no real-money exchange is connected.</p><p id="status">Checking service configuration…</p></section><div class="grid"><section class="card"><h2>Order configuration</h2><form id="form"><label>Symbol</label><input name="symbol" value="BTCUSDT" pattern="[A-Za-z0-9]+" required><label>Side</label><select name="side"><option>BUY</option><option>SELL</option></select><label>Order type</label><select name="type" id="type"><option>MARKET</option><option>LIMIT</option></select><label>Quantity</label><input name="quantity" type="number" min="0.001" step="0.001" value="0.001" required><label id="priceLabel" hidden>Limit price (USDT)</label><input name="price" id="price" type="number" min="0.01" step="0.01" placeholder="Required for LIMIT" hidden><button id="submit" type="submit">Submit testnet order</button></form></section><section class="card"><h2>Execution result</h2><p class="small">The form is disabled for live trading. If credentials are absent, use the dry-run preview.</p><pre id="result">Choose order details to preview a testnet order.</pre><button type="button" id="preview" style="background:#30363d;color:#fff">Preview only (no order)</button></section></div><p class="warning" style="margin-top:18px">Safety: this application is restricted to Binance Futures Testnet. Never put API secrets in the browser. Configure BINANCE_API_KEY and BINANCE_API_SECRET as server-side environment variables in Render. Use testnet keys with trading permission only.</p><p class="small">Source: <a href="https://github.com/aradhana-bit/binance-trading-bot">aradhana-bit/binance-trading-bot</a></p></main><script>const form=document.getElementById('form'),type=document.getElementById('type'),price=document.getElementById('price'),label=document.getElementById('priceLabel'),result=document.getElementById('result'),submit=document.getElementById('submit');type.onchange=()=>{const show=type.value==='LIMIT';price.hidden=!show;label.hidden=!show;price.required=show};async function status(){try{const r=await fetch('/api/status'),d=await r.json();document.getElementById('status').textContent=d.credentials_configured?'Testnet API configured · '+d.mode:'Dry-run mode · Testnet API credentials not configured';submit.disabled=!d.credentials_configured}catch(e){document.getElementById('status').textContent='Status check unavailable'}}status();document.getElementById('preview').onclick=()=>{const d=Object.fromEntries(new FormData(form));result.textContent=JSON.stringify({mode:'DRY RUN — no order submitted',testnet:true,...d},null,2)};form.onsubmit=async e=>{e.preventDefault();submit.disabled=true;result.textContent='Submitting to Binance Futures Testnet…';try{const r=await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(form)))});const d=await r.json();result.textContent=JSON.stringify(d,null,2)}catch(err){result.textContent=err.message}finally{status()}};</script></body></html>"""

@app.get("/")
def home():
    return PAGE

@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "binance-futures-testnet-bot"})

@app.get("/api/status")
def status():
    configured = bool(os.getenv("BINANCE_API_KEY") and os.getenv("BINANCE_API_SECRET"))
    return jsonify({"status": "ok", "mode": "BINANCE_FUTURES_TESTNET", "credentials_configured": configured, "testnet": True})

@app.post("/api/order")
def order():
    if not (os.getenv("BINANCE_API_KEY") and os.getenv("BINANCE_API_SECRET")):
        return jsonify({"error": "Testnet API credentials are not configured. Preview mode is available without credentials."}), 503
    data = request.get_json(silent=True) or {}
    try:
        symbol = str(data.get("symbol", "")).upper()
        side = str(data.get("side", "")).upper()
        order_type = str(data.get("type", "")).upper()
        quantity = float(data.get("quantity", 0))
        price = float(data["price"]) if data.get("price") not in (None, "") else None
        if not symbol.isalnum() or side not in {"BUY", "SELL"} or order_type not in {"MARKET", "LIMIT"} or quantity <= 0:
            return jsonify({"error": "Invalid symbol, side, order type or quantity."}), 400
        if order_type == "LIMIT" and (price is None or price <= 0):
            return jsonify({"error": "A positive price is required for LIMIT orders."}), 400
        from bot.orders import OrderManager
        response = OrderManager().place_order(symbol, side, order_type, quantity, price)
        safe = {k: response.get(k) for k in ("symbol", "orderId", "status", "side", "type", "origQty", "price", "avgPrice", "executedQty")}
        return jsonify({"mode": "BINANCE_FUTURES_TESTNET", "testnet": True, "order": safe})
    except Exception as exc:
        return jsonify({"error": str(exc), "testnet": True}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
