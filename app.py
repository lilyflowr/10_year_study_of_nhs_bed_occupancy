"""NHS bed occupancy story dashboard. Run: streamlit run app.py"""
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

NAME = "Ibinabo Adiela"
EMAIL, PHONE = "ibinaboadiela@gmail.com", "+2348161158650"
LINKS = [("LinkedIn", "https://linkedin.com/in/ibinaboadiela"), ("GitHub", "https://github.com/lilyflowr"),
         ("Portfolio", "https://ibinaboadiela.vercel.app")]
INK, PINE, LEAF, TANGERINE, BERRY, GOLD = "#14362B", "#1B7F5B", "#8BC34A", "#F77F00", "#D62862", "#FFC43D"
SAFE, CEILING = 85, 92
QUARTERS = ["June", "September", "December", "March"]
SECTORS = [("General & acute", "Gen_Acute", PINE), ("Mental illness", "Mental", BERRY),
           ("Maternity", "Maternity", TANGERINE), ("Learning disability", "LD", "#5E60CE")]

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
.stApp{background:#FBF6EC}
.block-container{padding:3.5rem 1.5rem 2rem;max-width:1400px}
[data-testid="stSidebar"]{background:linear-gradient(175deg,#0F3D2E,#1B6B4F)}
[data-testid="stSidebar"] label p{color:#fff}
.nb{font-family:'Plus Jakarta Sans','Segoe UI',sans-serif;color:#14362B;line-height:1.45}
.nb *{box-sizing:border-box}
.me{color:#fff}.me .n{font-size:22px;font-weight:800}
.me a{display:block;text-align:center;color:#fff!important;text-decoration:none;background:rgba(255,255,255,.15);
 border-radius:30px;padding:8px 12px;margin-top:8px;font-size:13px;font-weight:600;overflow-wrap:anywhere}
.me a:hover{background:#FFC43D;color:#14362B!important}
.hero{background:linear-gradient(105deg,#0F3D2E,#1B7F5B 60%,#3A9D5D);color:#fff;border-radius:26px;padding:24px 30px;border-bottom:8px solid #FFC43D}
.hero .h{font-size:clamp(22px,3vw,32px);font-weight:800;line-height:1.2}.hero .p{margin-top:8px;font-size:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:14px;margin:14px 0}
.kpis div{background:#fff;border-radius:18px;padding:15px 18px;border-left:9px solid;box-shadow:0 6px 18px rgba(60,45,10,.10)}
.kpis b{display:block;font-size:26px;font-weight:800}.kpis span{font-size:12.5px;font-weight:600}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.card{background:#fff;border-radius:24px;padding:20px;box-shadow:0 8px 24px rgba(60,45,10,.09);min-width:0;display:flex;flex-direction:column}
.wide{grid-column:1/-1}
.t{font-size:17px;font-weight:800;line-height:1.3}.s{font-size:12.5px;color:#5F7A6F;margin:3px 0 14px}
.cols{position:relative;height:250px;margin:14px 0 4px;display:flex;align-items:flex-end;gap:2%;padding:0 4px}
.col{flex:1;border-radius:10px 10px 3px 3px;position:relative;min-width:0}
.col b{position:absolute;top:-23px;left:50%;transform:translateX(-50%);font-size:12px;background:#fff;border-radius:6px;padding:0 3px;z-index:2}
.lim{position:absolute;left:0;right:0;border-top:2px dashed}
.xl{display:flex;gap:2%;padding:0 4px;font-size:11px;color:#5F7A6F}.xl span{flex:1;text-align:center;min-width:0}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:12px;font-weight:600;margin-top:10px}
.key i{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:6px;vertical-align:-1px}
.heat{display:grid;gap:4px;font-size:12px;text-align:center;flex:1;grid-auto-rows:minmax(24px,1fr)}
.heat div{border-radius:7px;display:flex;align-items:center;justify-content:center;font-weight:700}
.heat .lab{font-weight:600;color:#5F7A6F}
.db{display:grid;grid-template-columns:58px minmax(0,1fr) 58px;gap:10px;align-items:center;font-size:12px;flex:1;min-height:24px}
.db .ax{position:relative;height:14px}
.db .ax u{position:absolute;top:5px;height:4px;background:#F3E3C3;border-radius:4px}
.db .ax i{position:absolute;top:0;width:14px;height:14px;border-radius:50%;transform:translateX(-50%)}
.db b{text-align:right}
.tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;flex:1}
.tile{background:#FBF6EC;border-radius:16px;padding:12px 14px;display:flex;flex-direction:column}
.tile b{font-size:26px;font-weight:800}.tile span{font-size:12px;font-weight:600}
.tile svg{width:100%;flex:1;min-height:46px;margin-top:8px;overflow:visible}
.r{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(50px,1fr) 56px;gap:10px;align-items:center;font-size:12.5px;flex:1 0 auto;min-height:36px;padding:3px 0}
.r .tr{position:relative;height:14px}
.r .tr i{position:absolute;left:0;top:5px;height:4px;border-radius:4px}
.r .tr em{position:absolute;top:0;width:14px;height:14px;border-radius:50%;transform:translateX(-50%)}
.r .tr u{position:absolute;top:-4px;bottom:-4px;border-left:2px dashed #14362B}
.r b{text-align:right}
.steps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.step{border-radius:18px;padding:14px 16px;background:#FBF6EC;border-top:6px solid}
.step b{display:block;font-size:14px}.step span{font-size:12.5px}
@media(max-width:850px){.grid,.steps{grid-template-columns:minmax(0,1fr)}.card{padding:15px}
 .cols,.xl{gap:4px}.col b{font-size:9.5px}.xl span{font-size:9px}}
</style>"""


@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "data.csv")


def occ(d, sector="Gen_Acute"):
    """Occupied over available beds, summed before dividing."""
    beds = d[f"Available_{sector}"].sum()
    return d[f"Occupied_{sector}"].sum() / beds * 100 if beds else None


def series(d, by, sector="Gen_Acute"):
    g = d.groupby(by, observed=True)[[f"Available_{sector}", f"Occupied_{sector}"]].sum()
    g = g[g.iloc[:, 0] > 0]
    return g.iloc[:, 1] / g.iloc[:, 0] * 100


def colour(v):
    return BERRY if v > CEILING else TANGERINE if v > SAFE else PINE


def card(title, sub, body, wide=False):
    return f'<div class="card{" wide" if wide else ""}"><div class="t">{title}</div><div class="s">{sub}</div>{body}</div>'


def columns(values, labels):
    lo = max(0, int(min(values.min(), SAFE) // 10 * 10) - 10)
    hi = 100
    h = lambda v: max((v - lo) / (hi - lo) * 100, 1)
    bars = "".join(f'<div class="col" title="{l}: {v:.2f}%" style="height:{h(v)}%;background:{colour(v)}"><b>{v:.1f}</b></div>' for l, v in zip(labels, values))
    lines = "".join(f'<div class="lim" style="bottom:{h(v)}%;border-color:{INK};opacity:{o}"></div>' for v, o in ((SAFE, .45), (CEILING, .9)))
    key = "".join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in
                  ((BERRY, f"Above {CEILING}%"), (TANGERINE, f"{SAFE} to {CEILING}%"), (PINE, f"{SAFE}% or lower")))
    return (f'<div class="cols">{lines}{bars}</div><div class="xl">' + "".join(f"<span>{l}</span>" for l in labels)
            + f'</div><div class="key">{key}<span>Dashed lines: {SAFE}% and {CEILING}%. Axis starts at {lo}%.</span></div>')


def heatmap(d):
    g = d.groupby(["Year", "Period"])[["Available_Gen_Acute", "Occupied_Gen_Acute"]].sum()
    g = (g["Occupied_Gen_Acute"] / g["Available_Gen_Acute"] * 100).unstack()
    cols = [q for q in QUARTERS if q in g.columns]
    cells = '<div></div>' + "".join(f'<div class="lab">{q[:3]}</div>' for q in cols)
    for year, row in g.iterrows():
        cells += f'<div class="lab">{year}</div>'
        for q in cols:
            v = row[q]
            if pd.isna(v):
                cells += "<div></div>"
                continue
            bg = "#D62862" if v > CEILING else "#F77F00" if v >= 90 else "#FFC43D" if v > SAFE else "#8BC34A"
            cells += f'<div style="background:{bg};color:{"#fff" if v >= 90 else INK}">{v:.1f}</div>'
    return f'<div class="heat" style="grid-template-columns:62px repeat({len(cols)},minmax(0,1fr))">{cells}</div>'


def dumbbell(g):
    """g: average beds per year, columns a (available) and o (occupied)."""
    lo, hi = g["o"].min() * .98, g["a"].max() * 1.01
    x = lambda v: (v - lo) / (hi - lo) * 100
    rows = "".join(
        f'<div class="db"><span>{y}</span><div class="ax"><u style="left:{x(r.o)}%;width:{x(r.a) - x(r.o)}%"></u>'
        f'<i title="Occupied {r.o:,.0f}" style="left:{x(r.o)}%;background:{BERRY}"></i><i title="Available {r.a:,.0f}" style="left:{x(r.a)}%;background:{PINE}"></i></div>'
        f'<b>{r.a - r.o:,.0f}</b></div>' for y, r in g.iterrows())
    return (rows + f'<div class="key"><span><i style="background:{BERRY}"></i>Occupied</span><span><i style="background:{PINE}"></i>Available</span>'
            '<span>Number on the right: empty beds</span></div>')


def spark(values, c):
    if len(values) < 2:
        return ""
    lo, hi = values.min(), values.max()
    pts = " ".join(f"{i / (len(values) - 1) * 100:.1f},{36 - (v - lo) / ((hi - lo) or 1) * 32:.1f}" for i, v in enumerate(values))
    return (f'<svg viewBox="0 0 100 40" preserveAspectRatio="none"><polyline points="{pts}" fill="none" stroke="{c}" '
            'stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>')


def tiles(d):
    out = ""
    for name, key, c in SECTORS:
        v = series(d, "Year", key)
        trend = v if len(v) > 1 else series(d, "Period", key).reindex(QUARTERS).dropna()
        if len(v):
            out += f'<div class="tile"><span>{name}</span><b style="color:{c}">{v.iloc[-1]:.1f}%</b><span>{v.index[-1]}</span>{spark(trend, c)}</div>'
    return f'<div class="tiles">{out}</div>'


def lollipops(items):
    lo = max(0, int(min(v for _, v in items) // 10 * 10) - 10)
    x = lambda v: (v - lo) / (100 - lo) * 100
    return "".join(
        f'<div class="r"><span>{escape(n)}</span><div class="tr"><i style="width:{x(v)}%;background:{colour(v)}"></i>'
        f'<u style="left:{x(CEILING)}%"></u><em style="left:{x(v)}%;background:{colour(v)}"></em></div><b>{v:.1f}%</b></div>'
        for n, v in items)


def short(name):
    return name.title().replace("Nhs Foundation Trust", "").replace("Nhs Trust", "").replace("'S", "'s").replace(" And ", " and ").strip()


def render(d):
    years = sorted(d["Year"].unique())
    last = years[-1]
    now = d[d["Year"] == last]
    by_year = series(d, "Year")
    value = by_year.loc[last]
    beds = d.groupby("Year")[["Available_Gen_Acute", "Occupied_Gen_Acute"]].sum()
    beds = beds.div(d.groupby("Year")["Period"].nunique(), axis=0)
    beds.columns = ["a", "o"]
    free = beds.loc[last, "a"] - beds.loc[last, "o"]

    trusts = now.groupby("Org_Name")[["Available_Gen_Acute", "Occupied_Gen_Acute"]].sum()
    quarters = now.groupby("Org_Name")["Period"].nunique()
    trusts = trusts[trusts["Available_Gen_Acute"] / quarters >= 200]
    trusts = (trusts["Occupied_Gen_Acute"] / trusts["Available_Gen_Acute"] * 100).sort_values(ascending=False)
    over = int((trusts > CEILING).sum())

    span = f"{years[0]} to {last}" if len(years) > 1 else last
    record = len(by_year) > 1 and value == by_year.max()
    headline = f"Hospital beds were {value:.1f}% full in {last}" + (f", the highest in {len(by_year)} years" if record else "")
    out = (f'<div class="nb"><div class="hero"><div class="h">{headline}</div><div class="p">General and acute beds open overnight in NHS England, '
           f'{span}. {SAFE}% is a widely cited safe level; {CEILING}% is the NHS planning maximum.</div></div>')

    base = "2019-20" if "2019-20" in years and last > "2019-20" else years[0]
    kpis = [(f"Occupancy, {last}", f"{value:.1f}%", colour(value)), ("Empty beds on an average night", f"{free:,.0f}", PINE)]
    if base != last:
        kpis += [(f"Change in occupied beds since {base}", f"{(beds.loc[last, 'o'] / beds.loc[base, 'o'] - 1) * 100:+.1f}%", BERRY),
                 (f"Change in available beds since {base}", f"{(beds.loc[last, 'a'] / beds.loc[base, 'a'] - 1) * 100:+.1f}%", GOLD)]
    if len(trusts):
        kpis.append((f"Larger trusts above {CEILING}% full", f"{over} of {len(trusts)}", TANGERINE))
    out += '<div class="kpis">' + "".join(f'<div style="border-color:{c}"><b>{v}</b><span>{k}</span></div>' for k, v, c in kpis) + '</div><div class="grid">'

    if len(years) > 1:
        vals, labels, unit = by_year, list(by_year.index), "year"
    else:
        vals = series(d, "Period").reindex(QUARTERS).dropna()
        labels, unit = [q[:3] for q in vals.index], "quarter"
    above = int((vals > SAFE).sum())
    out += card(f"Occupancy was above {SAFE}% in {above} of {len(vals)} {unit}s", "General and acute bed occupancy, %", columns(vals, labels), wide=True)

    q = series(d, "Period").sort_values(ascending=False)
    if len(years) > 1:
        season = f"{q.index[0]} quarters are the fullest" if len(q) > 1 else f"{q.index[0]} quarter by year"
        out += card(season, f"Occupancy by quarter end. Red is above {CEILING}%.", heatmap(d))

        if base != last:
            grew = beds.loc[last, "o"] / beds.loc[base, "o"] > beds.loc[last, "a"] / beds.loc[base, "a"]
            why = "Demand for beds grew faster than supply" if grew else "Bed supply kept pace with demand"
            sub = f"Average beds a night. Compare {last} with {base}."
        else:
            why, sub = "How many beds were left empty", "Average beds a night"
        out += card(why, sub, dumbbell(beds))

    reg = series(now[now["Region"] != "Former trusts"], "Region").sort_values(ascending=False)
    sector_title = "Pressure differs sharply by type of bed"
    sector_sub = f"Latest occupancy, with the trend " + (f"from {years[0]} to {last}" if len(years) > 1 else f"by quarter in {last}")
    out += card(sector_title, sector_sub, tiles(d))
    if len(reg) > 1:
        out += card(f"{reg.index[0]} was the fullest region", f"{last}. Dashed line marks {CEILING}%.", lollipops(list(reg.items())))
    else:
        full = series(d, ["Year", "Period"]).sort_values(ascending=False).head(7)
        out += card(f"The fullest quarter was {full.index[0][1]} {full.index[0][0]}", f"Top quarters. Dashed line marks {CEILING}%.",
                    lollipops([(f"{p} {y}", v) for (y, p), v in full.items()]))

    if len(trusts) >= 5:
        out += card("The fullest larger trusts had almost no spare beds", f"{last}, trusts averaging 200 or more beds",
                    lollipops([(short(n), v) for n, v in trusts.head(8).items()]))
        bands = [(f"Above 95%", int((trusts > 95).sum())), (f"{CEILING} to 95%", int(((trusts > CEILING) & (trusts <= 95)).sum())),
                 (f"{SAFE} to {CEILING}%", int(((trusts > SAFE) & (trusts <= CEILING)).sum())), (f"{SAFE}% or lower", int((trusts <= SAFE).sum()))]
        top = max(n for _, n in bands) or 1
        body = '<div class="cols">' + "".join(
            f'<div class="col" style="height:{max(n / top * 92, 1)}%;background:{c}"><b>{n}</b></div>'
            for (_, n), c in zip(bands, [BERRY, "#F0668F", TANGERINE, PINE])) + '</div><div class="xl">' + "".join(f"<span>{l}</span>" for l, _ in bands) + "</div>"
        out += card(f"{over} of {len(trusts)} larger trusts ran above {CEILING}%", f"Number of trusts in each occupancy band, {last}", body)

    steps = []
    if value > SAFE:
        short_beds = now["Occupied_Gen_Acute"].sum() / (SAFE / 100) - now["Available_Gen_Acute"].sum()
        steps.append((f"Plan against {SAFE}%, not {CEILING}%", f"At {last} demand, reaching {SAFE}% needs about {short_beds / now['Period'].nunique():,.0f} more beds, or the same saving through shorter stays.", BERRY))
    steps.append(("Fix discharge delays first", "Track patients ready to leave each day and agree social care capacity with local councils.", TANGERINE))
    if over:
        steps.append((f"Target the {over} trust{'s' if over > 1 else ''} above {CEILING}%", "Review their discharge timing and length of stay before adding beds everywhere.", PINE))
    if len(q) > 1:
        steps.append((f"Prepare ahead of the {q.index[0]} quarter", f"It averages {q.iloc[0]:.1f}% in this selection.", GOLD))
    out += card("What to do next", "Suggested actions. KH03 does not measure discharge delays, so check those against local data.",
                '<div class="steps">' + "".join(f'<div class="step" style="border-color:{c}"><b>{a}</b><span>{b}</span></div>' for a, b, c in steps) + "</div>", wide=True)
    return out + "</div></div>"


st.set_page_config(page_title=f"NHS bed occupancy | {NAME}", layout="wide", initial_sidebar_state="expanded")
st.html(CSS)
df = load()
with st.sidebar:
    links = "".join(f'<a href="{u}" target="_blank">{n}</a>' for n, u in LINKS)
    st.html(f'<div class="nb me"><div class="n">{NAME}</div><div>Data analyst</div>'
            f'<a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{PHONE}">{PHONE}</a>{links}</div>')
    for col, label in [("Year", "Year"), ("Period", "Quarter ending"), ("Region", "Region"), ("Org_Name", "Trust")]:
        options = [q for q in QUARTERS if q in set(df[col])] if col == "Period" else sorted(df[col].unique())
        chosen = st.multiselect(label, options, placeholder="All")
        if chosen:
            df = df[df[col].isin(chosen)]

if df.empty or not df["Available_Gen_Acute"].sum():
    st.info("No general and acute beds match these filters. Remove one to continue.")
    st.stop()
st.html(CSS + render(df))
with st.expander("How the numbers are calculated"):
    st.write("Occupancy is occupied beds divided by available beds, summed before dividing. Bed counts are averages of "
             "quarterly averages. Trust comparisons use trusts averaging at least 200 general and acute beds. Regions follow "
             "each trust's latest NHS region; trusts that closed or merged before the current regions existed are left out "
             "of the regional chart only. Source: NHS England KH03, beds open overnight.")
