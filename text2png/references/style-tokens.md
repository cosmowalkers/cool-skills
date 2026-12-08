# Style Tokens（自动生成）

> 由 `tools/build-style-tokens.py` 从 `tools/_content.py` 的 `STYLES` 导出，共 20 套风格。
> **这是风格定义的唯一真源**：生成 HTML 时直接取对应风格的 `bg` / 字体 / `vars` / `css`，
> 截图 `--bg` 传同一色值（或省略，让 screenshot.ts 自动读取 HTML 的 `:root{--bg}`）。

## 速查表

| Style | 名称 | bg | 标题字体 | 正文字体 | 数字字体 |
|-------|------|----|----------|----------|----------|
| `warm` | 暖橙报告 | `#faf6ee` | 'Playfair Display','Noto Serif SC',serif | 'Noto Sans SC',sans-serif | 'Playfair Display',serif |
| `editorial` | 杂志排版 | `#f8f9fa` | 'Cormorant Garamond','Noto Serif SC',serif | 'Lora','Noto Serif SC',serif | 'Cormorant Garamond',serif |
| `macaron` | 马卡龙甜品 | `#fef9f9` | 'Quicksand','Noto Sans SC',sans-serif | 'Nunito','Noto Sans SC',sans-serif | 'Quicksand',sans-serif |
| `brutalist` | 新粗野主义 | `#ffffff` | 'Archivo','Noto Sans SC',sans-serif | 'Archivo','Noto Sans SC',sans-serif | 'Archivo Black','Archivo',sans-serif |
| `ocean` | 海洋微风 | `#f5f9fc` | 'Outfit','Noto Sans SC',sans-serif | 'Outfit','Noto Sans SC',sans-serif | 'Outfit',sans-serif |
| `paper` | 手绘涂鸦 | `#f3f5f9` | 'Caveat','ZCOOL XiaoWei',cursive | 'Nunito','Noto Sans SC',sans-serif | 'Caveat',cursive |
| `art-nouveau` | 新艺术运动 | `#f2f5f0` | 'Italiana','Noto Serif SC',serif | 'Cormorant Garamond','Noto Serif SC',serif | 'Italiana',serif |
| `swiss` | 瑞士国际主义 | `#ffffff` | 'Archivo','Noto Sans SC',sans-serif | 'Archivo','Noto Sans SC',sans-serif | 'Archivo',sans-serif |
| `glass` | 玻璃拟态 | `#f0f2f7` | 'Outfit','Noto Sans SC',sans-serif | 'Outfit','Noto Sans SC',sans-serif | 'Outfit',sans-serif |
| `bauhaus` | 包豪斯几何 | `#f6f1e4` | 'Jost','Noto Sans SC',sans-serif | 'Jost','Noto Sans SC',sans-serif | 'Jost',sans-serif |
| `riso` | 孔版印刷 | `#f2ece0` | 'Bricolage Grotesque','Noto Sans SC',sans-serif | 'Work Sans','Noto Sans SC',sans-serif | 'Bricolage Grotesque',sans-serif |
| `botanical` | 植物图鉴 | `#f2f1e7` | 'Fraunces','Noto Serif SC',serif | 'Karla','Noto Sans SC',sans-serif | 'Fraunces',serif |
| `memphis` | 孟菲斯波普 | `#f6f3ec` | 'Bungee','Noto Sans SC',sans-serif | 'Albert Sans','Noto Sans SC',sans-serif | 'Bungee',sans-serif |
| `cyberpunk` | 赛博朋克 | `#0b0914` | 'Orbitron',sans-serif | 'Rajdhani','Noto Sans SC',sans-serif | 'Orbitron',sans-serif |
| `midnight` | 午夜蓝调 | `#080d1f` | 'Manrope','Noto Sans SC',sans-serif | 'DM Sans','Noto Sans SC',sans-serif | 'Manrope',sans-serif |
| `neo-chinese` | 新中式 | `#16162b` | 'ZCOOL XiaoWei','Noto Serif SC',serif | 'Noto Serif SC','Noto Sans SC',serif | 'ZCOOL XiaoWei',serif |
| `terminal` | 终端黑客 | `#0a0a0a` | 'VT323',monospace | 'Share Tech Mono','Noto Sans SC',monospace | 'VT323',monospace |
| `industrial` | 工业金属 | `#1a1a1c` | 'Bebas Neue','Noto Sans SC',sans-serif | 'Barlow Condensed','Noto Sans SC',sans-serif | 'Bebas Neue',sans-serif |
| `blueprint` | 工程蓝图 | `#0b3054` | 'IBM Plex Sans','Noto Sans SC',sans-serif | 'IBM Plex Sans','Noto Sans SC',sans-serif | 'IBM Plex Mono',monospace |
| `graphite` | 石墨高级灰 | `#17181b` | 'Sora','Noto Sans SC',sans-serif | 'Sora','Noto Sans SC',sans-serif | 'Sora',sans-serif |

## 风格定义明细

### warm — 暖橙报告

- **bg**: `#faf6ee`
- **fonts**: head `'Playfair Display','Noto Serif SC',serif` / body `'Noto Sans SC',sans-serif` / num `'Playfair Display',serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#2e2410;--text2:#6a5a40;--muted:#8a6f52;--line:#e2d8c4;--arrow:#c0a06a;--a1:#c0622a;--a2:#8f6c1f;--a3:#8a6a2a;--a4:#a04a2a;--radius:12px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:url("data:image/svg+xml,%3Csvg width='40' height='40' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.035'/%3E%3C/svg%3E")}.card{border:1px solid var(--line);box-shadow:0 1px 2px rgba(120,90,50,.06)}.card.hi{border-color:var(--a1);box-shadow:0 3px 10px rgba(192,98,42,.16)}.kicker{color:var(--a2)}
```

### editorial — 杂志排版

- **bg**: `#f8f9fa`
- **fonts**: head `'Cormorant Garamond','Noto Serif SC',serif` / body `'Lora','Noto Serif SC',serif` / num `'Cormorant Garamond',serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Lora:wght@400;500;600&family=Libre+Franklin:wght@400;500;600&family=Noto+Serif+SC:wght@500;700&family=Noto+Sans+SC:wght@400;500&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#1a1a1a;--text2:#555;--muted:#767676;--line:#dee2e6;--rule:#c0392b;--arrow:#222;--a1:#c0392b;--a2:#2c3e50;--a3:#8e7c3a;--a4:#567;--radius:2px; }
```

- **风格专属 CSS**:

```css
.title{font-size:34px;font-weight:700;letter-spacing:-.01em}.card{border:0;border-top:2px solid var(--rule);border-radius:0;padding:14px 16px}.card.hi{border-top-width:4px}.kicker,.tag{font-family:'Libre Franklin',sans-serif;font-size:10px;text-transform:uppercase;letter-spacing:.18em;color:var(--rule)}.badge{background:transparent;color:var(--rule);border:1px solid var(--rule);font-family:'Libre Franklin',sans-serif}
```

### macaron — 马卡龙甜品

- **bg**: `#fef9f9`
- **fonts**: head `'Quicksand','Noto Sans SC',sans-serif` / body `'Nunito','Noto Sans SC',sans-serif` / num `'Quicksand',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&family=Nunito:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#4a3f3f;--text2:#7a6668;--muted:#856f70;--line:#f0e0e0;--arrow:#ffaaa5;--a1:#ffaaa5;--a2:#a8e6cf;--a3:#ffd3b6;--a4:#ffefa1;--radius:22px; }
```

- **风格专属 CSS**:

```css
.title{font-size:30px;font-weight:700;color:#5f4f4f}.card{border:2px solid var(--line);box-shadow:0 3px 12px rgba(255,170,165,.15);padding:16px 18px}.card.hi{border-color:#e88a84;background:#fff0f0;box-shadow:0 4px 18px rgba(255,170,165,.25)}.kicker,.tag{font-size:12px;text-transform:none;letter-spacing:.04em;color:#b0564f;font-weight:700}.badge{background:var(--a2);color:#33604e;border-radius:99px;font-weight:700}.num{color:#c05a50}
```

### brutalist — 新粗野主义

- **bg**: `#ffffff`
- **fonts**: head `'Archivo','Noto Sans SC',sans-serif` / body `'Archivo','Noto Sans SC',sans-serif` / num `'Archivo Black','Archivo',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;600;700;800&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#111;--text2:#555;--muted:#767676;--line:#111;--arrow:#111;--a1:#ff3b00;--a2:#0047ff;--a3:#ffd700;--a4:#00c040;--radius:0px; }
```

- **风格专属 CSS**:

```css
.title{font-size:38px;font-weight:800;letter-spacing:-.02em;text-transform:uppercase}.card{border:4px solid var(--line);box-shadow:8px 8px 0 #111;padding:14px 18px}.card.hi{border-color:var(--a1);box-shadow:8px 8px 0 var(--a1)}.kicker,.tag{font-family:'Archivo',sans-serif;font-size:12px;font-weight:700;letter-spacing:.02em;background:#111;color:#fff;display:inline-block;padding:2px 10px}.badge{background:var(--a2);color:#fff;border-radius:0;font-weight:800}
```

### ocean — 海洋微风

- **bg**: `#f5f9fc`
- **fonts**: head `'Outfit','Noto Sans SC',sans-serif` / body `'Outfit','Noto Sans SC',sans-serif` / num `'Outfit',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#1a3a4a;--text2:#4a687a;--muted:#5d7c8a;--line:#d5e5f0;--arrow:#2680a8;--a1:#2680a8;--a2:#1f7c81;--a3:#e56a45;--a4:#6ab0e0;--radius:12px; }
```

- **风格专属 CSS**:

```css
body{background:linear-gradient(180deg,#f0f7fb 0%,#f5f9fc 40%,#e8f2f8 100%)}.card{border:1px solid var(--line);box-shadow:0 2px 8px rgba(42,138,176,.08)}.card.hi{border-color:var(--a1);box-shadow:0 4px 16px rgba(42,138,176,.14)}.kicker,.tag{font-size:10px;text-transform:uppercase;letter-spacing:.12em;color:var(--a2)}.badge{background:var(--a1);color:#fff}.num{color:var(--a1)}
```

### paper — 手绘涂鸦

- **bg**: `#f3f5f9`
- **fonts**: head `'Caveat','ZCOOL XiaoWei',cursive` / body `'Nunito','Noto Sans SC',sans-serif` / num `'Caveat',cursive`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&family=Nunito:wght@400;500;600;700&family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@400;500&display=swap`
- **CSS vars**:

```css
:root { --card:#fdfdfe;--text:#2a2830;--text2:#5a6070;--muted:#6f7789;--line:#d0d4e0;--sketch:#6b7280;--arrow:#e08850;--a1:#e08850;--a2:#5a9e6f;--a3:#a86878;--a4:#d8a830;--radius:8px; }
```

- **风格专属 CSS**:

```css
.title,.card h3{font-family:'Caveat','ZCOOL XiaoWei',cursive}.title{font-size:34px}.card{border:2px dashed var(--sketch);transform:rotate(-.35deg)}.card:nth-child(even){transform:rotate(.4deg)}.card.hi{border-style:solid;border-color:var(--a1)}.kicker{font-family:'Caveat',cursive;font-size:15px;letter-spacing:0;color:#b05e2f}.badge{background:var(--a2);color:#fff;transform:rotate(-2deg)}
```

### art-nouveau — 新艺术运动

- **bg**: `#f2f5f0`
- **fonts**: head `'Italiana','Noto Serif SC',serif` / body `'Cormorant Garamond','Noto Serif SC',serif` / num `'Italiana',serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Italiana&family=Cormorant+Garamond:wght@300;400;600;700&family=Noto+Serif+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#fcfdfa;--text:#283020;--text2:#6a7050;--muted:#6f6f52;--line:#d4dcd0;--curve:#6a8a48;--arrow:#7a8a40;--a1:#7a8a40;--a2:#8a6a24;--a3:#9c6478;--a4:#5090a0;--radius:16px 4px 16px 4px; }
```

- **风格专属 CSS**:

```css
.title{font-size:34px;font-weight:400;font-style:italic;color:#5a7a38}.card{border:0;border-left:3px solid var(--curve);border-radius:0 20px 20px 0;padding:14px 18px}.card.hi{border-left-width:6px;border-left-color:var(--a3)}.kicker,.tag{font-family:'Italiana',serif;font-size:12px;text-transform:none;font-style:italic;letter-spacing:.06em;color:var(--a2)}.wrap{background-image:url("data:image/svg+xml,%3Csvg width='60' height='60' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M10 30 Q30 5 50 30' fill='none' stroke='%237a8a40' stroke-width='.5' opacity='.08'/%3E%3Cpath d='M10 35 Q30 55 50 35' fill='none' stroke='%238a6a24' stroke-width='.5' opacity='.08'/%3E%3C/svg%3E")}.badge{background:transparent;color:var(--a3);border:1px solid var(--a3)}
```

### swiss — 瑞士国际主义

- **bg**: `#ffffff`
- **fonts**: head `'Archivo','Noto Sans SC',sans-serif` / body `'Archivo','Noto Sans SC',sans-serif` / num `'Archivo',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#fafafa;--text:#111;--text2:#5a5a5a;--muted:#767676;--line:#e5e5e5;--strong:#111;--arrow:#111;--a1:#111;--a2:#e03a3a;--a3:#1a6ab5;--a4:#666;--radius:0px; }
```

- **风格专属 CSS**:

```css
.title{font-size:40px;font-weight:300;letter-spacing:-.03em}.card{border:0;border-top:1px solid var(--line);padding:14px 0}.card:last-child{border-bottom:1px solid var(--line)}.card.hi{border-top:3px solid var(--a2);border-bottom:0}.kicker,.tag{font-family:'Archivo',sans-serif;font-size:9px;text-transform:uppercase;letter-spacing:.3em;font-weight:700}.badge{background:var(--a3);color:#fff;border-radius:0;font-weight:600}
```

### glass — 玻璃拟态

- **bg**: `#f0f2f7`
- **fonts**: head `'Outfit','Noto Sans SC',sans-serif` / body `'Outfit','Noto Sans SC',sans-serif` / num `'Outfit',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Outfit:wght@200;300;400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:rgba(255,255,255,.62);--card2:rgba(255,255,255,.85);--text:#1a1c2a;--text2:#5a6080;--muted:#6d7690;--line:rgba(0,0,0,.08);--arrow:#4a72e8;--a1:#4a72e8;--a2:#38a068;--a3:#d07050;--a4:#4468c8;--radius:18px; }
```

- **风格专属 CSS**:

```css
body{background:radial-gradient(600px 400px at 10% 20%,rgba(74,114,232,.13),transparent),radial-gradient(500px 350px at 85% 75%,rgba(56,150,142,.10),transparent),var(--bg)}.card{border:1px solid var(--line);backdrop-filter:blur(14px);box-shadow:0 4px 16px rgba(0,0,0,.06),0 1px 3px rgba(0,0,0,.04)}.card.hi{background:var(--card2);border-color:rgba(74,114,232,.25);box-shadow:0 6px 24px rgba(74,114,232,.12)}
```

### bauhaus — 包豪斯几何

- **bg**: `#f6f1e4`
- **fonts**: head `'Jost','Noto Sans SC',sans-serif` / body `'Jost','Noto Sans SC',sans-serif` / num `'Jost',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#fffdf6;--text:#1f1d17;--text2:#565244;--muted:#767161;--line:#d9d0b8;--arrow:#c8402e;--a1:#c8402e;--a2:#e3a51c;--a3:#1e5aa8;--a4:#23211a;--radius:0px; }
```

- **风格专属 CSS**:

```css
.title{font-size:34px;font-weight:700;text-transform:uppercase;letter-spacing:.02em}.card{border:2px solid #23211a}.card.hi{border-color:var(--a1);background:rgba(200,64,46,.07)}.kicker,.tag{font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:.2em;color:var(--a3)}.badge{background:var(--a1);color:#fff;border-radius:0;font-weight:600}.num{color:var(--a1)}
```

### riso — 孔版印刷

- **bg**: `#f2ece0`
- **fonts**: head `'Bricolage Grotesque','Noto Sans SC',sans-serif` / body `'Work Sans','Noto Sans SC',sans-serif` / num `'Bricolage Grotesque',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;700;800&family=Work+Sans:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#fffdf7;--text:#1c2b3a;--text2:#4a5c6e;--muted:#5f6f83;--line:#c9d6e2;--arrow:#e5326e;--a1:#e5326e;--a2:#1f6fb2;--a3:#b02656;--a4:#174a7c;--radius:2px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:radial-gradient(rgba(229,50,110,.05) 1px,transparent 1.3px);background-size:7px 7px}.title{font-size:34px;font-weight:800;letter-spacing:-.01em;color:var(--a2);text-shadow:2.5px 2.5px 0 rgba(229,50,110,.45)}.card{border:0}.card.hi{background:rgba(229,50,110,.10)}.kicker,.tag{font-family:'Work Sans',sans-serif;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.18em;color:var(--a3)}.badge{background:var(--a1);color:#fff;border-radius:2px;font-weight:700}.num{color:var(--a1)}
```

### botanical — 植物图鉴

- **bg**: `#f2f1e7`
- **fonts**: head `'Fraunces','Noto Serif SC',serif` / body `'Karla','Noto Sans SC',sans-serif` / num `'Fraunces',serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Fraunces:wght@400;500;600;700&family=Karla:wght@400;500;600;700&family=Noto+Serif+SC:wght@500;700&family=Noto+Sans+SC:wght@400;500&display=swap`
- **CSS vars**:

```css
:root { --card:#fbfaf3;--text:#1e2a1e;--text2:#4f5e4c;--muted:#647459;--line:#d8dcc8;--arrow:#2f6b45;--a1:#2f6b45;--a2:#a8842f;--a3:#b4552d;--a4:#3f6f74;--radius:18px; }
```

- **风格专属 CSS**:

```css
.title{font-size:32px;font-weight:600;letter-spacing:-.01em}.card{border:1px solid var(--line);border-radius:18px 6px 18px 6px}.card.hi{border-color:var(--a1);background:rgba(47,107,69,.06)}.kicker,.tag{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.16em;color:var(--a2)}.badge{background:var(--a1);color:#fff;font-weight:600}.num{color:var(--a1)}
```

### memphis — 孟菲斯波普

- **bg**: `#f6f3ec`
- **fonts**: head `'Bungee','Noto Sans SC',sans-serif` / body `'Albert Sans','Noto Sans SC',sans-serif` / num `'Bungee',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Bungee&family=Albert+Sans:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#ffffff;--text:#2b2419;--text2:#5f5642;--muted:#77705c;--line:#2b2419;--arrow:#e0447c;--a1:#e0447c;--a2:#0e7890;--a3:#f2a71b;--a4:#3f8f4f;--radius:12px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:url("data:image/svg+xml,%3Csvg width='120' height='120' xmlns='http://www.w3.org/2000/svg'%3E%3Ccircle cx='22' cy='26' r='9' fill='none' stroke='%23e0447c' stroke-width='2.5' opacity='.18'/%3E%3Cpath d='M86 16l10 18H76z' fill='%23f2a71b' opacity='.17'/%3E%3Cpath d='M26 94q8-14 16 0t16 0' fill='none' stroke='%232b2419' stroke-width='2.5' opacity='.14'/%3E%3Cpath d='M94 80a14 14 0 0 1 14 14H94z' fill='%230e7890' opacity='.15'/%3E%3Ccircle cx='64' cy='56' r='3.5' fill='%23e0447c' opacity='.16'/%3E%3C/svg%3E")}.title{font-size:30px;letter-spacing:.02em;text-transform:uppercase;color:#2b2419}.card{border:2.5px solid var(--line)}.card.hi{background:rgba(242,167,27,.16)}.kicker,.tag{font-family:'Albert Sans',sans-serif;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.18em;color:var(--a2)}.badge{background:var(--a3);color:#2b2419;font-family:'Bungee',sans-serif;font-weight:400;font-size:10px;border-radius:99px}.num{color:var(--a1)}body .bar-fill{background:linear-gradient(180deg,var(--a3),var(--a1))}
```

### cyberpunk — 赛博朋克

- **bg**: `#0b0914`
- **fonts**: head `'Orbitron',sans-serif` / body `'Rajdhani','Noto Sans SC',sans-serif` / num `'Orbitron',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Rajdhani:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:rgba(18,14,32,.92);--text:#e6e6f4;--text2:#a5a2c4;--muted:#8b88ad;--line:rgba(0,255,255,.22);--arrow:#00ffff;--a1:#00ffff;--a2:#ff2e7e;--a3:#ffd23f;--a4:#00ff88;--radius:4px; }
```

- **风格专属 CSS**:

```css
body{background:linear-gradient(180deg,#0b0914 0%,#121025 100%)}.wrap{background-image:repeating-linear-gradient(0deg,transparent,transparent 2px,rgba(0,255,255,.03) 2px,rgba(0,255,255,.03) 4px)}.title{text-transform:uppercase;letter-spacing:.08em;text-shadow:0 0 20px rgba(0,255,255,.45),0 0 60px rgba(0,255,255,.15)}.card{border:1px solid var(--line);box-shadow:0 0 16px rgba(0,255,255,.1),inset 0 0 20px rgba(0,255,255,.04)}.card.hi{border-color:var(--a1);box-shadow:0 0 24px rgba(0,255,255,.25)}.kicker,.tag{font-family:'Share Tech Mono',monospace;color:var(--a2);text-transform:uppercase;letter-spacing:.1em}.badge{color:#000;background:var(--a1)}
```

### midnight — 午夜蓝调

- **bg**: `#080d1f`
- **fonts**: head `'Manrope','Noto Sans SC',sans-serif` / body `'DM Sans','Noto Sans SC',sans-serif` / num `'Manrope',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&family=DM+Sans:wght@400;500;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#0f1830;--text:#e2e0f0;--text2:#9a9cba;--muted:#7e82a8;--line:#1a2440;--arrow:#c9a84c;--a1:#c9a84c;--a2:#5b8dd9;--a3:#e8c97a;--a4:#4a6fa5;--radius:8px; }
```

- **风格专属 CSS**:

```css
.title{font-weight:300;letter-spacing:.06em;color:#f0e6c8}.card{border:1px solid var(--line);box-shadow:0 2px 8px rgba(0,0,0,.3)}.card.hi{border-color:var(--a1);box-shadow:0 0 0 1px var(--a1),0 4px 16px rgba(201,168,76,.15)}.kicker,.tag{font-size:10px;text-transform:uppercase;letter-spacing:.16em;color:var(--a1);font-weight:600}.badge{background:var(--a1);color:#080d1f;font-weight:700}.num{color:var(--a1)}
```

### neo-chinese — 新中式

- **bg**: `#16162b`
- **fonts**: head `'ZCOOL XiaoWei','Noto Serif SC',serif` / body `'Noto Serif SC','Noto Sans SC',serif` / num `'ZCOOL XiaoWei',serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=ZCOOL+XiaoWei&family=Noto+Serif+SC:wght@400;500;700;900&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#22203a;--text:#e8d5b7;--text2:#a09888;--muted:#948b7e;--line:#2a2838;--arrow:#dd6a50;--a1:#dd6a50;--a2:#d4a853;--a3:#2d5a87;--a4:#8b5e3c;--radius:6px; }
```

- **风格专属 CSS**:

```css
.title{font-size:32px;font-weight:400;color:var(--a2);letter-spacing:.06em}.card{border:1px solid var(--line);border-left:3px solid var(--a1);padding:14px 18px}.card.hi{border-left-color:var(--a2);border-left-width:5px;background:rgba(212,168,83,.06)}.kicker,.tag{font-family:'ZCOOL XiaoWei',serif;font-size:12px;letter-spacing:.12em;color:#e08870}.num{color:var(--a2)}.badge{background:var(--a2);color:#16162b;font-weight:700}
```

### terminal — 终端黑客

- **bg**: `#0a0a0a`
- **fonts**: head `'VT323',monospace` / body `'Share Tech Mono','Noto Sans SC',monospace` / num `'VT323',monospace`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=VT323&family=Noto+Sans+SC:wght@400;500&display=swap`
- **CSS vars**:

```css
:root { --card:#121212;--text:#33ff33;--text2:#22cc22;--muted:#2f8f3f;--line:#1a3a1a;--arrow:#ffaa00;--a1:#33ff33;--a2:#ffaa00;--a3:#ff3333;--a4:#33ccff;--radius:0px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:repeating-linear-gradient(0deg,transparent,transparent 2px,rgba(51,255,51,.03) 2px,rgba(51,255,51,.03) 4px)}.title{font-size:22px;color:var(--a2);text-shadow:0 0 8px rgba(255,170,0,.5)}.title::before{content:'> ';color:var(--a1)}.card{border:1px solid var(--line);box-shadow:inset 0 0 12px rgba(51,255,51,.06)}.card.hi{border-color:var(--a1);box-shadow:inset 0 0 16px rgba(51,255,51,.1),0 0 8px rgba(51,255,51,.15)}.kicker,.tag{font-family:'VT323',monospace;font-size:14px;color:var(--a2);text-transform:uppercase}.badge{background:var(--a2);color:#000}
```

### industrial — 工业金属

- **bg**: `#1a1a1c`
- **fonts**: head `'Bebas Neue','Noto Sans SC',sans-serif` / body `'Barlow Condensed','Noto Sans SC',sans-serif` / num `'Bebas Neue',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow+Condensed:wght@300;400;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#242428;--text:#e0e0e0;--text2:#9a9a9a;--muted:#8a8a92;--line:#333;--arrow:#ff6600;--a1:#ff6600;--a2:#ffaa00;--a3:#cc3300;--a4:#888;--radius:2px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(255,255,255,.015) 3px,rgba(255,255,255,.015) 4px)}.title{font-size:44px;font-weight:400;letter-spacing:.04em;text-transform:uppercase;color:var(--a1);border-bottom:4px solid var(--a1);padding-bottom:6px}.card{border:2px solid var(--line);box-shadow:inset 0 0 0 1px rgba(255,255,255,.03)}.card.hi{border-color:var(--a1);background:rgba(255,102,0,.04)}.kicker,.tag{font-family:'Barlow Condensed',sans-serif;font-size:12px;text-transform:uppercase;letter-spacing:.12em;color:var(--a2)}.badge{background:var(--a1);color:#000;font-weight:700;border-radius:0}
```

### blueprint — 工程蓝图

- **bg**: `#0b3054`
- **fonts**: head `'IBM Plex Sans','Noto Sans SC',sans-serif` / body `'IBM Plex Sans','Noto Sans SC',sans-serif` / num `'IBM Plex Mono',monospace`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:rgba(255,255,255,.05);--text:#eef5fc;--text2:#b9cfe4;--muted:#8fa9c2;--line:rgba(238,245,252,.35);--arrow:#8fd0ff;--a1:#8fd0ff;--a2:#ffd27a;--a3:#7ce0b0;--a4:#ffffff;--radius:0px; }
```

- **风格专属 CSS**:

```css
.wrap{background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:28px 28px}.title{font-size:30px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;border-bottom:2px solid var(--a1);padding-bottom:8px}.card{border:1px solid var(--line)}.card.hi{border-color:var(--a1);background:rgba(143,208,255,.1);box-shadow:inset 0 0 0 1px rgba(143,208,255,.3)}.kicker,.tag{font-family:'IBM Plex Mono',monospace;font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--a2)}.badge{background:var(--a2);color:#0b3054;font-family:'IBM Plex Mono',monospace;border-radius:0;font-weight:600}
```

### graphite — 石墨高级灰

- **bg**: `#17181b`
- **fonts**: head `'Sora','Noto Sans SC',sans-serif` / body `'Sora','Noto Sans SC',sans-serif` / num `'Sora',sans-serif`
- **Google Fonts**: `https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap`
- **CSS vars**:

```css
:root { --card:#1f2126;--text:#edeef0;--text2:#b7bcc4;--muted:#878d97;--line:#2c3036;--arrow:#5d9bf0;--a1:#5d9bf0;--a2:#45bd8e;--a3:#e2a03f;--a4:#e07b7b;--radius:10px; }
```

- **风格专属 CSS**:

```css
.title{font-size:32px;font-weight:600;letter-spacing:-.01em}.card{border:1px solid var(--line);background:linear-gradient(180deg,#23262c,#1f2126)}.card.hi{border-color:var(--a1);box-shadow:0 0 0 1px rgba(93,155,240,.35),0 6px 20px rgba(0,0,0,.35)}.kicker,.tag{font-size:10px;text-transform:uppercase;letter-spacing:.18em;color:var(--a1);font-weight:500}.badge{background:var(--a1);color:#101216;font-weight:700}.num{color:var(--a1)}
```
