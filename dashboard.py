import sys
import subprocess
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque

HISTORY_SIZE = 150
UPDATE_INTERVAL = 100 
x_data = deque(maxlen=HISTORY_SIZE)
price_data = deque(maxlen=HISTORY_SIZE)
ma_fast_data = deque(maxlen=HISTORY_SIZE)
ma_slow_data = deque(maxlen=HISTORY_SIZE)
portfolio_data = deque(maxlen=HISTORY_SIZE)

buys_x, buys_y = [], []
sells_x, sells_y = [], []

peak_equity = 10000.0
max_drawdown = 0.0
t = 0
is_paused = False
print("Compiling Strategy Engine...")
res = subprocess.run(["g++", "-O2", "algo_strategy.cpp", "-o", "strategy"])
if res.returncode != 0:
    print("❌ Compilation Failed!")
    sys.exit(1)

process = subprocess.Popen(["./strategy"], stdout=subprocess.PIPE, text=True)
plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [3, 1]})
fig.suptitle('HFT Engine (Press SPACE to Pause)', fontsize=16, color='white', fontweight='bold')
fig.patch.set_facecolor('#1e1e1e')

def style_axis(ax, title):
    ax.set_facecolor('#1e1e1e')
    ax.set_title(title, color='#dddddd')
    ax.grid(True, color='#333333', linestyle='--', alpha=0.5)
    ax.tick_params(colors='#aaaaaa')

style_axis(ax1, "Market Data & SMA Strategy")
style_axis(ax2, "Portfolio Value (P&L)")
line_price, = ax1.plot([], [], color='#00ffcc', label='Price', linewidth=1.5)
line_fast, = ax1.plot([], [], color='#ffee00', label='Fast MA', alpha=0.8, linestyle='--')
line_slow, = ax1.plot([], [], color='#ff00ff', label='Slow MA', alpha=0.8, linestyle='--')
line_pnl, = ax2.plot([], [], color='#00ff00', linewidth=2)
ax1.legend(loc='upper left', facecolor='#333333', labelcolor='white')

def on_key(event):
    global is_paused
    if event.key == ' ':
        is_paused = not is_paused
        status = "PAUSED" if is_paused else "RUNNING"
        # Update title to show state
        fig.suptitle(f'HFT Engine - {status} (Press SPACE to toggle)', 
                     fontsize=16, color='yellow' if is_paused else 'white', fontweight='bold')
fig.canvas.mpl_connect('key_press_event', on_key)

def update(frame):
    global t, peak_equity, max_drawdown, is_paused
    if is_paused:
        return
    line = process.stdout.readline()
    if not line: return
    
    try:
        parts = line.split()
        if len(parts) < 5: return
        price, fast, slow, signal, equity = float(parts[0]), float(parts[1]), float(parts[2]), parts[3], float(parts[4])
        if equity > peak_equity: peak_equity = equity
        dd = (peak_equity - equity) / peak_equity * 100
        if dd > max_drawdown: max_drawdown = dd
        t += 1
        x_data.append(t)
        price_data.append(price)
        ma_fast_data.append(fast)
        ma_slow_data.append(slow)
        portfolio_data.append(equity)
        if signal == "BUY":
            ax1.annotate('B', (t, price), xytext=(t, price-2), 
                         arrowprops=dict(facecolor='lime', shrink=0.05, width=2, headwidth=6), 
                         color='lime', fontsize=8, fontweight='bold')
        elif signal == "SELL":
            ax1.annotate('S', (t, price), xytext=(t, price+2), 
                         arrowprops=dict(facecolor='red', shrink=0.05, width=2, headwidth=6), 
                         color='red', fontsize=8, fontweight='bold')
        line_price.set_data(x_data, price_data)
        line_fast.set_data(x_data, ma_fast_data)
        line_slow.set_data(x_data, ma_slow_data)
        line_pnl.set_data(x_data, portfolio_data)
        ax1.set_xlim(max(0, t - HISTORY_SIZE), t + 5)
        ax1.set_ylim(min(price_data)-2, max(price_data)+2)
        ax2.set_xlim(max(0, t - HISTORY_SIZE), t + 5)
        ax2.set_ylim(min(portfolio_data)-20, max(portfolio_data)+20)
        line_pnl.set_color('#00ff00' if equity >= 10000 else '#ff3333')
        ax2.set_title(f"Portfolio Value (Max Drawdown: {max_drawdown:.2f}%)", color='#dddddd')

    except ValueError:
        pass

ani = animation.FuncAnimation(fig, update, interval=UPDATE_INTERVAL, cache_frame_data=False)
plt.show()
process.kill()