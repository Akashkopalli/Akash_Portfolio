import re
import os

filepath = r'c:\Users\kopal\Downloads\Akash_Portfolio\style.css'
with open(filepath, 'r', encoding='utf-8') as f:
    css = f.read()

replacements = [
    (r'background: linear-gradient\(-45deg, #020c1b, #091e3e, #0a192f, #0f2b5a\);', 'background: linear-gradient(-45deg, var(--bg-grad-1), var(--bg-grad-2), var(--bg-grad-3), var(--bg-grad-4));'),
    (r'radial-gradient\(1\.5px 1\.5px at 20px 30px, #ffffff, rgba\(0,0,0,0\)\)', 'radial-gradient(1.5px 1.5px at 20px 30px, var(--sparkle-1), rgba(0,0,0,0))'),
    (r'radial-gradient\(2px 2px at 40px 70px, rgba\(56,189,248,0\.9\), rgba\(0,0,0,0\)\)', 'radial-gradient(2px 2px at 40px 70px, var(--sparkle-2), rgba(0,0,0,0))'),
    (r'radial-gradient\(1px 1px at 90px 40px, #ffffff, rgba\(0,0,0,0\)\)', 'radial-gradient(1px 1px at 90px 40px, var(--sparkle-1), rgba(0,0,0,0))'),
    (r'radial-gradient\(2\.5px 2\.5px at 160px 120px, rgba\(56,189,248,0\.6\), rgba\(0,0,0,0\)\)', 'radial-gradient(2.5px 2.5px at 160px 120px, var(--sparkle-3), rgba(0,0,0,0))'),
    (r'radial-gradient\(1\.5px 1\.5px at 200px 180px, #ffffff, rgba\(0,0,0,0\)\)', 'radial-gradient(1.5px 1.5px at 200px 180px, var(--sparkle-1), rgba(0,0,0,0))'),
    (r'radial-gradient\(2px 2px at 250px 90px, rgba\(56,189,248,0\.8\), rgba\(0,0,0,0\)\)', 'radial-gradient(2px 2px at 250px 90px, var(--sparkle-4), rgba(0,0,0,0))'),
    (r'background-color: rgba\(2, 12, 27, 0\.5\);', 'background-color: var(--nav-bg);'),
    (r'border-bottom: 1px solid rgba\(255, 255, 255, 0\.05\);', 'border-bottom: 1px solid var(--border-light);'),
    (r'color: #fff;', 'color: var(--text-white);'),
    (r'color: #020c1b;', 'color: var(--btn-solid-text);'),
    (r'background-color: #7dd3fc;', 'background-color: var(--accent-hover);'),
    (r'border: 2px solid #fff;', 'border: 2px solid var(--text-white);'),
    (r'background-color: transparent;', 'background-color: transparent;'),
    (r'background-color: #fff;', 'background-color: var(--text-white);'),
    (r'border: 6px solid rgba\(255, 255, 255, 0\.1\);', 'border: 6px solid var(--border-med);'),
    (r'background-color: rgba\(56, 189, 248, 0\.1\);', 'background-color: var(--frame-1-bg);'),
    (r'border: 2px solid rgba\(56, 189, 248, 0\.3\);', 'border: 2px solid var(--frame-1-border);'),
    (r'background-color: rgba\(255, 255, 255, 0\.05\);', 'background-color: var(--frame-2-bg);'),
    (r'border: 2px solid rgba\(255, 255, 255, 0\.1\);', 'border: 2px solid var(--border-med);'),
    (r'border-bottom: 2px solid rgba\(255, 255, 255, 0\.1\);', 'border-bottom: 2px solid var(--border-med);'),
    (r'border: 1px solid rgba\(255,255,255,0\.1\);', 'border: 1px solid var(--border-med);'),
    (r'border: 1px solid rgba\(56, 189, 248, 0\.2\);', 'border: 1px solid var(--frame-1-border);'),
    (r'background-color: #fcfcfc;', 'background-color: var(--cert-card-bg);'),
    (r'border-bottom: 1px solid #eee;', 'border-bottom: 1px solid var(--border-light);'),
    (r'background-color: #f4f4f4;', 'background-color: var(--cert-info-bg);'),
    (r'color: #111;', 'color: var(--cert-title);'),
    (r'color: #555;', 'color: var(--cert-issuer);'),
    (r'background-color: rgba\(2, 12, 27, 0\.95\);', 'background-color: var(--modal-bg);'),
    (r'border: 1px solid #333;', 'border: 1px solid var(--border-med);'),
    (r'background-color: rgba\(255,255,255,0\.1\);', 'background-color: var(--border-med);'),
    (r'background-color: rgba\(255, 255, 255, 0\.03\);', 'background-color: var(--input-bg);'),
    (r'background-color: rgba\(255, 255, 255, 0\.08\);', 'background-color: var(--input-focus);'),
    (r'background-color: rgba\(2, 12, 27, 0\.9\);', 'background-color: var(--footer-bg);'),
    (r'border-top: 1px solid rgba\(255, 255, 255, 0\.05\);', 'border-top: 1px solid var(--border-light);'),
    (r'border: 1px solid rgba\(255, 255, 255, 0\.08\);', 'border: 1px solid var(--input-focus);'),
    (r'background-color: rgba\(2, 12, 27, 0\.8\);', 'background-color: var(--arrow-bg);'),
]

for old, new in replacements:
    css = re.sub(old, new, css)

vars_block = """
:root {
    --bg-card: rgba(255, 255, 255, 0.05);
    --text-main: #f8fafc; 
    --text-muted: #94a3b8; 
    --accent: #38bdf8; 
    --accent-hover: #7dd3fc;
    --bg-grad-1: #020c1b;
    --bg-grad-2: #091e3e;
    --bg-grad-3: #0a192f;
    --bg-grad-4: #0f2b5a;
    --sparkle-1: #ffffff;
    --sparkle-2: rgba(56,189,248,0.9);
    --sparkle-3: rgba(56,189,248,0.6);
    --sparkle-4: rgba(56,189,248,0.8);
    --nav-bg: rgba(2, 12, 27, 0.5);
    --text-white: #fff;
    --border-light: rgba(255, 255, 255, 0.05);
    --border-med: rgba(255, 255, 255, 0.1);
    --btn-solid-text: #020c1b;
    --frame-1-bg: rgba(56, 189, 248, 0.1);
    --frame-1-border: rgba(56, 189, 248, 0.3);
    --frame-2-bg: rgba(255, 255, 255, 0.05);
    --input-bg: rgba(255, 255, 255, 0.03);
    --input-focus: rgba(255, 255, 255, 0.08);
    --footer-bg: rgba(2, 12, 27, 0.9);
    --modal-bg: rgba(2, 12, 27, 0.95);
    --cert-card-bg: #1e293b;
    --cert-info-bg: #0f172a;
    --cert-border: rgba(255,255,255,0.1);
    --cert-title: #f8fafc;
    --cert-issuer: #94a3b8;
    --arrow-bg: rgba(2, 12, 27, 0.8);
}

[data-theme="light"] {
    --bg-card: rgba(0, 0, 0, 0.03);
    --text-main: #1e293b; 
    --text-muted: #475569; 
    --accent: #0ea5e9; 
    --accent-hover: #0284c7;
    --bg-grad-1: #f0f9ff;
    --bg-grad-2: #e0f2fe;
    --bg-grad-3: #bae6fd;
    --bg-grad-4: #e0f2fe;
    --sparkle-1: #0ea5e9;
    --sparkle-2: rgba(14,165,233,0.5);
    --sparkle-3: rgba(14,165,233,0.3);
    --sparkle-4: rgba(14,165,233,0.4);
    --nav-bg: rgba(255, 255, 255, 0.9);
    --text-white: #0f172a;
    --border-light: rgba(0, 0, 0, 0.05);
    --border-med: rgba(0, 0, 0, 0.1);
    --btn-solid-text: #ffffff;
    --frame-1-bg: rgba(14, 165, 233, 0.1);
    --frame-1-border: rgba(14, 165, 233, 0.3);
    --frame-2-bg: rgba(0, 0, 0, 0.05);
    --input-bg: rgba(0, 0, 0, 0.03);
    --input-focus: rgba(0, 0, 0, 0.08);
    --footer-bg: rgba(255, 255, 255, 0.95);
    --modal-bg: rgba(255, 255, 255, 0.95);
    --cert-card-bg: #ffffff;
    --cert-info-bg: #f8fafc;
    --cert-border: rgba(0,0,0,0.1);
    --cert-title: #0f172a;
    --cert-issuer: #475569;
    --arrow-bg: rgba(255, 255, 255, 0.8);
}
"""

css = re.sub(r':root\s*\{[^}]*\}', vars_block, css)

theme_switch_css = """
/* --- Theme Switch --- */
.theme-switch-wrapper {
    display: flex;
    align-items: center;
    margin-left: 2rem;
}
.theme-switch {
    display: inline-block;
    height: 28px;
    position: relative;
    width: 50px;
}
.theme-switch input {
    display: none;
}
.slider {
    background-color: var(--bg-card);
    border: 1px solid var(--border-med);
    bottom: 0;
    cursor: pointer;
    left: 0;
    position: absolute;
    right: 0;
    top: 0;
    transition: .4s;
}
.slider.round {
    border-radius: 28px;
}
.slider:before {
    background-color: #ff9800;
    bottom: 3px;
    content: "";
    height: 20px;
    left: 4px;
    position: absolute;
    transition: .4s;
    width: 20px;
    border-radius: 50%;
}
input:checked + .slider {
    background-color: var(--nav-bg);
}
input:checked + .slider:before {
    transform: translateX(20px);
}
"""

if '/* --- Theme Switch --- */' not in css:
    css += theme_switch_css

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(css)

print("Modified CSS and saved.")
