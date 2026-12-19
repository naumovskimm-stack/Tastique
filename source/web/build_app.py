import os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
"""App versions of the screens: same look as the design, driven by saved recipes (window.RB)."""
import os, json
g = {}
g['__file__'] = HERE + 'build.py'; exec(open(HERE + 'build.py').read(), g)
head, ROOT, overlay, tail, ORN, nav, BACK = g['head'], g['ROOT'], g['overlay'], g['tail'], g['ORN'], g['nav'], g['BACK']
H1, SC, CARD, BTN, BTN2, dish, RIBBON = g['H1'], g['SC'], g['CARD'], g['BTN'], g['BTN2'], g['dish'], g['RIBBON']
COOKCSS, ANIM, paint, FILTERS = g['COOKCSS'], g['ANIM'], g['paint'], g['FILTERS']
OUT = HERE + 'screens/'
os.makedirs(OUT, exist_ok=True)
files = {}

ICON = g['ICON']
def nav(active):
    out = '  <nav style="position: absolute; left: 0; right: 0; bottom: 0; height: 76px; background: #4A3220; border-top: 3px double #A8813F; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); z-index: 6">\n'
    for key, label, href in [('book', 'Recipes', 'Main.dc.html'), ('cart', 'Shopping list', 'Shopping.dc.html')]:
        on = href == active
        col = '#F6E2B0' if on else '#D7C3A0'
        under = 'border-bottom: 1px solid #F6E2B0; padding-bottom: 1px' if on else ''
        out += f'    <a href="{href}" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; text-decoration: none; color: {col}; font-family: \'Playfair Display\', serif; font-style: italic; font-size: 15px; font-weight: {600 if on else 400}">\n      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[key]}</svg><span style="{under}">{label}</span></a>\n'
    return out + '  </nav>\n'

def pic(cond_img, img_expr, kind_expr, w, h, radius='50%'):
    return (f'<sc-if value="{{{{ {cond_img} }}}}" hint-placeholder-val="{{{{ false }}}}"><img class="painted" src="{{{{ {img_expr} }}}}" alt="" style="width: {w}px; height: {h}px; object-fit: cover; border-radius: {radius}; display: block"></sc-if>'
            f'<sc-if value="{{{{ {cond_img}No }}}}" hint-placeholder-val="{{{{ true }}}}">{dish("{{ " + kind_expr + " }}", w - 10, int(h * 0.8))}</sc-if>')

GO = "function go(s) { location.hash = s; }\n"

# ---------------------------------------------------------------- Main
files['Main.dc.html'] = head('My recipe book') + ROOT + f'''  <div style="padding: 30px 26px 6px; display: flex; align-items: flex-start; justify-content: space-between">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">my recipe book</div>
      <h1 style="{H1}; font-size: 34px; line-height: 1.1; letter-spacing: 0.5px">Tastique</h1>
    </div>
    <a href="Settings.dc.html" aria-label="Settings" style="width: 44px; height: 44px; border-radius: 22px; display: flex; align-items: center; justify-content: center; color: #3A2716; border: 1px solid #A8865A">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"></path></svg>
    </a>
  </div>
  <div style="padding: 0 26px 8px">{ORN}</div>
  <sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="flex: 1; padding: 10px 34px 120px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 14px">
      <div style="width: 220px; height: 150px; opacity: 0.9">{dish('bowl', 220, 150)}</div>
      <h2 style="margin: 0; font-family: 'Playfair Display', serif; font-size: 24px; font-weight: 700">Your recipe book is empty</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.45; color: #6B5137">Share a recipe from Instagram, TikTok, YouTube or any recipe website, paste one, or write your own.</p>
      <a href="Share.dc.html" style="{BTN}; padding: 0 24px; margin-top: 6px">Add your first recipe</a>
    </div>
  </sc-if>
  <sc-if value="{{{{ hasRecipes }}}}" hint-placeholder-val="{{{{ true }}}}">
    <div style="padding: 0 26px 12px">
      <label style="display: flex; align-items: center; gap: 10px; height: 46px; border-bottom: 1px solid #8A6A45">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6B5137" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg>
        <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Search recipes</span>
        <input type="text" value="{{{{ q }}}}" onChange="{{{{ onQ }}}}" placeholder="Search by name, ingredient or tag" style="flex: 1; border: 0; outline: none; font: inherit; font-size: 17px; font-style: italic; background: transparent; color: #3A2716; min-width: 0">
      </label>
    </div>
    <div style="display: flex; gap: 6px; padding: 2px 26px 12px; overflow-x: auto; scrollbar-width: none">
      <sc-for list="{{{{ cats }}}}" as="c" hint-placeholder-count="5">
        <button type="button" onClick="{{{{ c.pick }}}}" style="flex: none; height: 40px; padding: 0 14px; border-radius: 3px; border: 1px solid #8A6A45; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}}; font-family: 'Playfair Display', serif; font-size: 15px; font-style: italic; cursor: pointer">{{{{ c.c }}}}</button>
      </sc-for>
    </div>
    <p style="margin: 0; padding: 0 26px 10px; font-size: 15px; font-style: italic; color: #6B5137">{{{{ countText }}}}</p>
    <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 22px 80px; margin-bottom: 92px; display: flex; flex-direction: column; gap: 14px">
      <sc-for list="{{{{ list }}}}" as="r" hint-placeholder-count="3">
        <a href="Recipe.dc.html" onClick="{{{{ r.open }}}}" onPointerDown="{{{{ r.down }}}}" onPointerMove="{{{{ r.move }}}}" onPointerUp="{{{{ r.up }}}}" onPointerCancel="{{{{ r.up }}}}" onContextMenu="{{{{ r.ctx }}}}" style="display: flex; gap: 14px; align-items: center; padding: 12px; {CARD}; text-decoration: none; color: #3A2716; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none">
          <div style="flex: none; width: 92px; height: 92px; border-radius: 50%; background: #F3E6C8; border: 1px solid #A8865A; outline: 1px solid #A8865A; outline-offset: 3px; display: flex; align-items: center; justify-content: center; overflow: hidden"><img src="{{{{ r.art }}}}" alt="" style="width: 104px; height: 76px; object-fit: contain; display: block"></div>
          <div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px">
            <span style="{SC}">{{{{ r.cat }}}}</span>
            <span style="font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 600; line-height: 1.2">{{{{ r.title }}}}</span>
            <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ r.meta }}}}</span>
            <div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; align-items: center">
              <sc-for list="{{{{ r.tagList }}}}" as="t" hint-placeholder-count="2"><span style="font-size: 14px; color: #6B5137">· {{{{ t.t }}}}</span></sc-for>
            </div>
          </div>
        </a>
      </sc-for>
      <sc-if value="{{{{ noMatch }}}}" hint-placeholder-val="{{{{ false }}}}">
        <p style="margin: 24px 0; text-align: center; color: #6B5137; font-size: 17px; font-style: italic">No recipes match.</p>
      </sc-if>
    </div>
    <a href="Share.dc.html" style="position: absolute; right: 22px; bottom: 96px; z-index: 6; padding: 0 22px; gap: 8px; {BTN}; border-radius: 28px; box-shadow: inset 0 0 0 3px #8E2F23, inset 0 0 0 4px #D9A98F, 0 6px 16px rgba(74,40,20,0.3)">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>Add a recipe</a>
  </sc-if>
  <sc-if value="{{{{ asking }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div onClick="{{{{ cancelDel }}}}" style="position: absolute; inset: 0; background: rgba(42,26,12,0.45); z-index: 8"></div>
    <div role="dialog" aria-label="Delete recipe" style="position: absolute; left: 12px; right: 12px; bottom: 12px; z-index: 9; padding: 20px 20px 16px; background: #F6ECD6; border: 1px solid #A8865A; border-radius: 10px; box-shadow: 0 10px 30px rgba(42,26,12,0.35); display: flex; flex-direction: column; gap: 10px">
      <div style="font-family: 'Playfair Display', serif; font-size: 20px; font-weight: 700; color: #3A2716">Delete “{{{{ delTitle }}}}”?</div>
      <div style="font-size: 16px; line-height: 1.4; color: #6B5137">It will be removed from your book and from your shopping list. This can’t be undone.</div>
      <button type="button" onClick="{{{{ confirmDel }}}}" style="{BTN}">Delete recipe</button>
      <button type="button" onClick="{{{{ cancelDel }}}}" style="{BTN2}">Keep it</button>
    </div>
  </sc-if>
''' + overlay(86) + nav('Main.dc.html') + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { cat: 'All', q: '', del: null }; }
  onShow() { this.state.del = null; this.lp = null; }
  renderVals() {
    const all = RB.recipes(), q = this.state.q.trim().toLowerCase();
    const list = all
      .filter(r => (this.state.cat === 'All' || r.cat === this.state.cat) && (!q || (r.title + ' ' + r.tags.join(' ') + ' ' + r.ingredients.map(i => i.name).join(' ')).toLowerCase().includes(q)))
      .map(r => ({
        title: r.title, cat: r.cat, art: RB_ingredientArt(r),
        meta: (r.minutes ? r.minutes + ' min · ' : '') + 'from ' + r.src,
        tagList: r.tags.map(t => ({ t })),
        open: e => { if (this.lp && this.lp.fired) { e.preventDefault(); this.lp = null; return; } RB.open(r.id); },
        down: e => {
          clearTimeout(this.lpT); this.lp = { id: r.id, x: e.clientX, y: e.clientY, fired: false };
          this.lpT = setTimeout(() => { if (this.lp && this.lp.id === r.id) { this.lp.fired = true; try { navigator.vibrate && navigator.vibrate(30); } catch (x) {} this.setState({ del: r.id }); } }, 550);
        },
        move: e => { if (this.lp && !this.lp.fired && (Math.abs(e.clientX - this.lp.x) > 12 || Math.abs(e.clientY - this.lp.y) > 12)) { clearTimeout(this.lpT); this.lp = null; } },
        up: () => { clearTimeout(this.lpT); },
        ctx: e => { e.preventDefault(); }
      }));
    const cats = ['All'].concat(RB.CATS).map(c => {
      const on = c === this.state.cat;
      return { c, pick: () => this.setState({ cat: c }), bg: on ? '#3A2716' : 'transparent', fg: on ? '#F6E8C8' : '#3A2716' };
    });
    const n = list.length;
    const del = this.state.del ? RB.get(this.state.del) : null;
    return {
      asking: !!del, delTitle: del ? del.title : '',
      confirmDel: () => { if (del) RB.remove(del.id); this.lp = null; this.setState({ del: null }); },
      cancelDel: () => { this.lp = null; this.setState({ del: null }); },
      empty: all.length === 0, hasRecipes: all.length > 0, cats, list, q: this.state.q,
      onQ: e => this.setState({ q: e.target.value }), noMatch: all.length > 0 && n === 0,
      countText: n + (n === 1 ? ' recipe' : ' recipes') + (n ? ' · hold a recipe to delete it' : '')
    };
  }
}""")

# ---------------------------------------------------------------- Share / Add
WHISK = f'<svg viewBox="0 0 220 130" width="240" height="142" role="img" aria-label="Reading the recipe">{paint(ANIM["whisk"], "#D9B46A", 110, 70, 100, 50)}</svg>'
files['Share.dc.html'] = head('Add a recipe', COOKCSS) + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Main.dc.html', 'Close')}</div>
  <svg width="0" height="0" aria-hidden="true" style="position: absolute">{FILTERS}</svg>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 28px; display: flex; flex-direction: column; gap: 16px">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">from anywhere</div>
      <h1 style="{H1}; font-size: 30px">Add a Recipe</h1>
      <div style="margin-top: 8px">{ORN}</div>
    </div>
    <sc-if value="{{{{ showLink }}}}" hint-placeholder-val="{{{{ true }}}}">
      <label style="display: flex; flex-direction: column; gap: 6px">
        <span style="{SC}">Paste a link</span>
        <span style="display: flex; gap: 8px">
          <textarea rows="1" inputmode="url" autocapitalize="off" autocorrect="off" spellcheck="false" onChange="{{{{ onLink }}}}" placeholder="https://…" aria-label="Recipe link" style="flex: 1; min-width: 0; height: 48px; box-sizing: border-box; padding: 12px 12px 0; resize: none; overflow: hidden; white-space: nowrap; line-height: 22px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font: inherit; font-size: 16px; color: #3A2716">{{{{ link }}}}</textarea>
          <button type="button" onClick="{{{{ read }}}}" style="flex: none; padding: 0 16px; {BTN}; height: 48px; font-size: 15px">Read</button>
        </span>
      </label>
    </sc-if>
    <sc-if value="{{{{ idle }}}}" hint-placeholder-val="{{{{ true }}}}">
      <p style="margin: 0; font-size: 16px; line-height: 1.45; color: #6B5137">Works with Instagram, TikTok, YouTube and Facebook posts that have the recipe written in the caption, and with recipe websites. You can also tap <em>Share</em> in any app and choose <em>Tastique</em>.</p>
      <div style="display: flex; align-items: center; gap: 10px"><span style="flex: 1; border-top: 1px solid #C9AE84"></span><span style="font-family: 'Pinyon Script', cursive; font-size: 22px; color: #8E2F23">or</span><span style="flex: 1; border-top: 1px solid #C9AE84"></span></div>
      <a href="Write.dc.html" style="display: flex; align-items: center; gap: 14px; padding: 14px 16px; {CARD}; text-decoration: none; color: #3A2716">
        <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#8E2F23" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none"><path d="M4 20h4L19 9l-4-4L4 16z"></path><path d="M14 6l4 4"></path></svg>
        <span style="display: flex; flex-direction: column; gap: 2px">
          <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">Write your own</span>
          <span style="font-size: 14px; font-style: italic; color: #6B5137">Type or paste a family recipe, with your own name for it</span>
        </span>
      </a>
      <button type="button" onClick="{{{{ toPaste }}}}" style="align-self: center; min-height: 44px; padding: 0; background: none; border: 0; font: inherit; font-size: 16px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">Or paste the recipe text</button>
    </sc-if>
    <sc-if value="{{{{ loading }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="display: flex; flex-direction: column; align-items: center; gap: 4px; padding-top: 10px">
        {WHISK}
        <span style="font-family: 'Pinyon Script', cursive; font-size: 24px; color: #8E2F23">reading the recipe…</span>
      </div>
    </sc-if>
    <sc-if value="{{{{ done }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="padding: 14px 16px; {CARD}">
        <label style="display: flex; flex-direction: column; gap: 4px; margin-bottom: 12px">
          <span style="{SC}">Name · tap to change it</span>
          <input type="text" value="{{{{ title }}}}" onChange="{{{{ onName }}}}" aria-label="Recipe name" style="height: 46px; box-sizing: border-box; padding: 0 10px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font-family: 'Playfair Display', serif; font-size: 19px; font-weight: 700; color: #3A2716">
        </label>
        <ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">
          <sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="5">
            <li style="display: flex; gap: 10px; align-items: flex-start">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#4F6136" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; margin-top: 3px"><path d="M5 12l5 5 9-10"></path></svg>
              <span style="display: flex; flex-direction: column">
                <span style="font-size: 17px; font-weight: 600">{{{{ s.t }}}}</span>
                <span style="font-size: 15px; font-style: italic; color: #6B5137; line-height: 1.35">{{{{ s.d }}}}</span>
              </span>
            </li>
          </sc-for>
        </ol>
      </div>
      <sc-if value="{{{{ hasFlags }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="padding: 14px 16px; border: 1px dashed #8E2F23; border-radius: 6px; background: #F6E3CF; display: flex; flex-direction: column; gap: 10px">
          <div style="font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 700; color: #6B2219">{{{{ flagTitle }}}}</div>
          <div style="font-size: 16px; line-height: 1.4">{{{{ flagText }}}}</div>
          <a href="Substitute.dc.html" style="{BTN}">Choose substitutes</a>
        </div>
      </sc-if>
      <sc-if value="{{{{ noFlags }}}}" hint-placeholder-val="{{{{ true }}}}">
        <a href="Recipe.dc.html" onClick="{{{{ commit }}}}" style="{BTN}">Save to my book</a>
      </sc-if>
    </sc-if>
    <sc-if value="{{{{ error }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="padding: 14px 16px; border: 1px dashed #8E2F23; border-radius: 6px; background: #F6E3CF; display: flex; flex-direction: column; gap: 8px">
        <div style="font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 700; color: #6B2219">{{{{ errTitle }}}}</div>
        <div style="font-size: 16px; line-height: 1.45">{{{{ errText }}}}</div>
      </div>
      <sc-if value="{{{{ needsLogin }}}}" hint-placeholder-val="{{{{ false }}}}">
        <button type="button" onClick="{{{{ login }}}}" style="{BTN}">{{{{ loginLabel }}}}</button>
      </sc-if>
      <button type="button" onClick="{{{{ toPaste }}}}" style="{BTN2}">Paste the recipe text instead</button>
    </sc-if>
    <sc-if value="{{{{ paste }}}}" hint-placeholder-val="{{{{ false }}}}">
      <p style="margin: 0; font-size: 16px; line-height: 1.45">Copy the recipe text or caption in the other app and paste it here.</p>
      <label style="display: flex; flex-direction: column; gap: 6px">
        <span style="{SC}">Name (optional)</span>
        <input type="text" value="{{{{ pasteName }}}}" onChange="{{{{ onPasteName }}}}" placeholder="Leave empty and Tastique will name it" style="height: 48px; box-sizing: border-box; padding: 0 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font: inherit; font-size: 17px; color: #3A2716">
      </label>
      <label style="display: flex; flex-direction: column; gap: 6px">
        <span style="{SC}">Recipe text</span>
        <textarea onChange="{{{{ onPaste }}}}" placeholder="Paste the recipe here…" style="height: 240px; box-sizing: border-box; padding: 10px 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2 repeating-linear-gradient(transparent 0 27px, #D9C6A2 27px 28px); font: inherit; font-size: 17px; line-height: 28px; resize: none">{{{{ pasteText }}}}</textarea>
      </label>
      <button type="button" onClick="{{{{ readText }}}}" style="{BTN}">Read this recipe</button>
      <button type="button" onClick="{{{{ toLink }}}}" style="align-self: flex-start; min-height: 44px; padding: 0; background: none; border: 0; font: inherit; font-size: 16px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">Back to pasting a link</button>
    </sc-if>
  </div>
''' + overlay(10) + tail(GO + r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { mode: 'idle', link: '', pasteText: '', pasteName: '', res: null, err: null }; }
  onShow() {
    window.__onShared = t => { window.__SHARED__ = t; window.__go('Share'); };
    if (RB.showPending) { RB.showPending = false; this.state = { mode: 'done', link: '', pasteText: '', pasteName: '', res: RB.pending, err: null }; return; }
    if (window.__SHARED__) { const l = window.__SHARED__; window.__SHARED__ = null; this.state = { mode: 'idle', link: l, pasteText: '', pasteName: '', res: null, err: null }; this.read(l); return; }
    if (this.state.mode !== 'loading' && this.state.mode !== 'paste') this.state = { mode: 'idle', link: '', pasteText: '', pasteName: '', res: null, err: null };
  }
  read(l) {
    const link = (l || this.state.link || '').trim();
    if (!link) return;
    // no link in it, but a whole recipe pasted into the link box: read it as text
    if (!/https?:\/\/|www\.|\.com\//i.test(link) && link.length > 60) { this.state.pasteText = link; this.state.link = ''; return this.readText(); }
    this.setState({ mode: 'loading', link });
    RB.importUrl(link).then(res => this.setState({ mode: 'done', res }), err => this.setState({ mode: 'error', err }));
  }
  readText() {
    const t = (this.state.pasteText || '').trim();
    if (!t) return;
    this.setState({ mode: 'loading' });
    RB.importText(t, this.state.pasteName).then(res => this.setState({ mode: 'done', res, pasteText: '', pasteName: '' }), err => this.setState({ mode: 'error', err }));
  }
  renderVals() {
    const st = this.state, res = st.res, r = res && res.recipe;
    let steps = [], flagTitle = '', flagText = '', errTitle = '', errText = '';
    if (r) {
      const conv = r.ingredients.filter(i => i.orig).length;
      steps = [
        { t: 'Read from ' + r.src, d: 'Found the recipe in the ' + res.part },
        { t: r.ingredients.length + ' ingredients, ' + r.steps.length + (r.steps.length === 1 ? ' step' : ' steps'), d: r.steps.filter(s => s.timer).length ? 'Cooking times picked out for timers' : 'Quantities picked out' },
        { t: conv ? 'Converted to grams and ml' : 'Measures checked', d: conv ? conv + ' measures converted, oven temperatures in °C' : 'Already in grams, ml and °C' },
        { t: 'Filed under ' + r.cat, d: r.tags.join(' · ') || 'You can change the chapter on the recipe page' },
        { t: 'Painted with its ingredients', d: 'A few of the recipe’s own ingredients go where the picture would be' }
      ];
      const n = res.flags.length;
      flagTitle = n === 1 ? 'One ingredient needs you' : n + ' ingredients need you';
      flagText = res.flags.map(f => f.label).join(', ') + (n === 1 ? ' may be hard to find here.' : ' may be hard to find here.') + ' Choose what to use instead.';
    }
    if (st.err) {
      if (st.err.message === 'login' && st.err.login) { errTitle = st.err.login + ' wants you to log in'; errText = st.err.login + ' only shows this post to people who are logged in. Log in once inside Tastique and I’ll read it for you. Your password goes to ' + st.err.login + ' only.'; }
      else if (st.err.message === 'noRecipe' && st.err.src === 'pasted text') { errTitle = 'No ingredients found'; errText = 'I couldn’t find a list of ingredients in that text. Put each ingredient on its own line, with “Ingredients” above them and the steps below, or use Write your own.'; }
      else if (st.err.message === 'noRecipe') { errTitle = 'No recipe found'; errText = 'I opened the ' + (st.err.src || 'link') + ' post but couldn’t find a list of ingredients in it. Some recipes are only spoken in the video or shown in the pictures.'; }
      else if (st.err.message === 'notLink') { errTitle = 'That isn’t a link'; errText = 'Copy the link with the Share button in Instagram, TikTok or your browser and paste it here, or paste the recipe text instead.'; }
      else { errTitle = 'Couldn’t read this link'; errText = st.err.message + ' Check that you’re online, or that the post is public.'; }
    }
    return {
      showLink: st.mode !== 'paste', idle: st.mode === 'idle', loading: st.mode === 'loading', done: st.mode === 'done', error: st.mode === 'error', paste: st.mode === 'paste',
      link: st.link, onLink: e => { this.state.link = e.target.value; }, read: () => this.read(),
      toPaste: () => this.setState({ mode: 'paste' }), toLink: () => this.setState({ mode: 'idle' }),
      pasteText: st.pasteText, onPaste: e => { this.state.pasteText = e.target.value; }, pasteName: st.pasteName, onPasteName: e => { this.state.pasteName = e.target.value; },
      onName: e => { const v = e.target.value.trim(); if (v && r) r.title = v.charAt(0).toUpperCase() + v.slice(1); }, readText: () => this.readText(),
      title: r ? r.title : '', steps, hasFlags: !!(res && res.flags.length), noFlags: !!(res && !res.flags.length), flagTitle, flagText,
      commit: () => RB.commit(), errTitle, errText,
      needsLogin: !!(st.err && st.err.login && RB.NATIVE), loginLabel: st.err && st.err.login ? 'Log in to ' + st.err.login : '',
      login: () => { const svc = st.err.login; RB.connect(svc, () => { if (RB.connected(svc)) this.read(st.link); }); }
    };
  }
}""")

# ---------------------------------------------------------------- Substitute
files['Substitute.dc.html'] = head('Ingredient check') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Share.dc.html')}</div>
  <sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="padding: 20px 26px"><p style="font-size: 17px">Nothing to check right now.</p><a href="Main.dc.html" style="{BTN}">Back to my recipes</a></div>
  </sc-if>
  <sc-if value="{{{{ some }}}}" hint-placeholder-val="{{{{ true }}}}">
    <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 16px; display: flex; flex-direction: column; gap: 14px">
      <div>
        <span style="{SC}">Ingredient check · {{{{ pos }}}}</span>
        <h1 style="{H1}; font-size: 28px; line-height: 1.15; margin-top: 4px">{{{{ label }}}} may be hard to find here</h1>
        <div style="margin-top: 10px">{ORN}</div>
        <p style="margin: 10px 0 0; font-size: 17px; line-height: 1.45">{{{{ needs }}}}</p>
      </div>
      <div role="radiogroup" aria-label="Substitute" style="display: flex; flex-direction: column; gap: 10px">
        <sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="3">
          <button type="button" role="radio" aria-checked="{{{{ o.on }}}}" onClick="{{{{ o.pick }}}}" style="display: flex; align-items: center; gap: 12px; text-align: left; padding: 12px 14px; border-radius: 6px; border: 1.5px solid {{{{ o.bd }}}}; background: {{{{ o.bg }}}}; font: inherit; color: #3A2716; cursor: pointer">
            <span style="flex: none; width: 22px; height: 22px; border-radius: 11px; border: 1.5px solid #8A6A45; display: flex; align-items: center; justify-content: center; box-sizing: border-box"><span style="width: 10px; height: 10px; border-radius: 5px; background: {{{{ o.fill }}}}"></span></span>
            <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">{{{{ o.t }}}}</span>
          </button>
        </sc-for>
        <label style="display: flex; flex-direction: column; gap: 4px; padding-top: 4px">
          <span style="{SC}">Or write your own</span>
          <input type="text" value="{{{{ custom }}}}" onChange="{{{{ onCustom }}}}" placeholder="What will you use?" style="height: 44px; border: 0; border-bottom: 1px solid #8A6A45; background: transparent; font: inherit; font-size: 17px; font-style: italic; outline: none">
        </label>
      </div>
      <p style="margin: 0; font-size: 15px; font-style: italic; color: #6B5137; line-height: 1.4">This change is for this recipe only. The original ingredient stays noted on the page.</p>
    </div>
    <div style="padding: 10px 26px 26px; display: flex; flex-direction: column; gap: 4px; position: relative; z-index: 6">
      <button type="button" onClick="{{{{ use }}}}" style="{BTN}">{{{{ useLabel }}}}</button>
      <button type="button" onClick="{{{{ keep }}}}" style="min-height: 44px; background: none; border: 0; font: inherit; font-size: 16px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">I can get it, keep it</button>
    </div>
  </sc-if>
''' + overlay(10) + tail(GO + r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { fi: 0, pick: 0, custom: '' }; }
  onShow() { this.state = { fi: 0, pick: 0, custom: '' }; }
  next(choice) {
    const p = RB.pending;
    if (!p) return;
    RB.applySub(this.state.fi, choice);
    if (this.state.fi + 1 < p.flags.length) this.setState({ fi: this.state.fi + 1, pick: 0, custom: '' });
    else { RB.commit(); go('Recipe'); }
  }
  renderVals() {
    const p = RB.pending;
    if (!p || !p.flags.length) return { none: true, some: false };
    const f = p.flags[this.state.fi], ing = p.recipe.ingredients[f.i], last = this.state.fi + 1 === p.flags.length;
    return {
      none: false, some: true, pos: (this.state.fi + 1) + ' of ' + p.flags.length, label: f.label,
      needs: 'The recipe asks for ' + (ing.amount ? ing.amount + ' ' : '') + ing.name.toLowerCase() + (ing.orig ? ' (originally ' + ing.orig + ')' : '') + '. What will you use?',
      opts: f.options.map((t, i) => { const on = i === this.state.pick && !this.state.custom; return { t, on: on ? 'true' : 'false', pick: () => this.setState({ pick: i, custom: '' }), bd: on ? '#8E2F23' : '#C9AE84', bg: on ? '#F8F0DC' : 'transparent', fill: on ? '#8E2F23' : 'transparent' }; }),
      custom: this.state.custom, onCustom: e => { this.state.custom = e.target.value; },
      use: () => this.next(this.state.custom.trim() || f.options[this.state.pick]),
      keep: () => this.next(null), useLabel: last ? 'Use this and save' : 'Use this'
    };
  }
}""")

# ---------------------------------------------------------------- Recipe
files['Recipe.dc.html'] = head('Recipe') + ROOT + f'''  <svg width="0" height="0" aria-hidden="true" style="position: absolute">{FILTERS}</svg>
  <sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="padding: 60px 30px; display: flex; flex-direction: column; gap: 14px"><p style="font-size: 18px">This recipe isn’t in your book.</p><a href="Main.dc.html" style="{BTN}">Back to my recipes</a></div>
  </sc-if>
  <sc-if value="{{{{ some }}}}" hint-placeholder-val="{{{{ true }}}}">
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding-bottom: 20px">
    <div style="padding: 18px 18px 0; display: flex; align-items: center; justify-content: space-between">
      {BACK('Main.dc.html', 'Back to recipes')}
      <div style="position: relative">
      <button type="button" onClick="{{{{ toggleCat }}}}" aria-expanded="{{{{ catOpenS }}}}" aria-label="Change chapter" style="height: 40px; padding: 0 12px; border: 1px solid #8A6A45; border-radius: 4px; background: transparent; color: #3A2716; font-family: 'Playfair Display', serif; font-size: 15px; font-style: italic; display: flex; align-items: center; gap: 6px; cursor: pointer">{{{{ r.cat }}}}
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M7 10l5-5 5 5M7 14l5 5 5-5"></path></svg></button>
        <sc-if value="{{{{ catOpen }}}}" hint-placeholder-val="{{{{ false }}}}">
          <div role="menu" style="position: absolute; right: 0; top: 46px; z-index: 8; min-width: 160px; padding: 6px; {CARD}; background: #FBF4E2; box-shadow: 0 8px 24px rgba(60,40,20,0.25); display: flex; flex-direction: column">
            <sc-for list="{{{{ cats }}}}" as="c" hint-placeholder-count="5">
              <button type="button" role="menuitemradio" aria-checked="{{{{ c.on }}}}" onClick="{{{{ c.pick }}}}" style="min-height: 44px; padding: 0 12px; text-align: left; border: 0; border-radius: 3px; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}}; font-family: 'Playfair Display', serif; font-size: 16px; font-style: italic; cursor: pointer">{{{{ c.n }}}}</button>
            </sc-for>
          </div>
        </sc-if>
      </div>
    </div>
    <div style="margin: 0 auto; width: 290px; height: 196px; border-radius: 50%; background: #F6EBCF; border: 1px solid #A8865A; outline: 1px solid #A8865A; outline-offset: 5px; display: flex; align-items: center; justify-content: center; overflow: hidden; box-shadow: inset 0 0 30px rgba(140,100,50,0.18)"><img src="{{{{ art }}}}" alt="" style="width: 276px; height: 200px; object-fit: contain; display: block"></div>
    <div class="keep" style="position: relative; margin-top: 18px">
      {RIBBON}
      <div style="position: absolute; left: 0; right: 0; top: 7px; text-align: center; font-family: 'Pinyon Script', cursive; font-size: 30px; color: #FBF1DC; line-height: 36px">Recipe</div>
    </div>
    <div style="padding: 8px 26px 0; display: flex; flex-direction: column; gap: 12px">
      <h1 style="{H1}; font-size: 28px; line-height: 1.15; text-align: center">{{{{ r.title }}}}</h1>
      <div style="display: flex; justify-content: center; flex-wrap: wrap; gap: 6px 14px; font-size: 16px; font-style: italic; color: #6B5137">
        <sc-for list="{{{{ metaList }}}}" as="m" hint-placeholder-count="3"><span>{{{{ m.t }}}}</span></sc-for>
      </div>
      <div style="display: flex; justify-content: center">{ORN}</div>
      <sc-if value="{{{{ hasUrl }}}}" hint-placeholder-val="{{{{ true }}}}">
        <a href="{{{{ r.url }}}}" style="align-self: center; min-height: 44px; display: flex; align-items: center; gap: 6px; font-size: 16px; font-style: italic">Saved from {{{{ r.src }}}} · open original
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"></path></svg></a>
      </sc-if>
      <div style="display: flex; align-items: baseline; justify-content: space-between; gap: 10px; margin-top: 4px">
        <h2 style="margin: 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">Ingredients</h2>
        <button type="button" onClick="{{{{ toggleAll }}}}" style="min-height: 40px; padding: 0; background: none; border: 0; font: inherit; font-size: 15px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">{{{{ allLabel }}}}</button>
      </div>
      <p style="margin: -6px 0 0; font-size: 15px; font-style: italic; color: #6B5137">Tap an ingredient to put it on your shopping list.</p>
      <ul style="list-style: none; margin: 0; padding: 0">
        <sc-for list="{{{{ ing }}}}" as="i" hint-placeholder-count="6">
          <li style="border-bottom: 1px solid #D9C6A2">
          <button type="button" onClick="{{{{ i.toggle }}}}" aria-pressed="{{{{ i.pressed }}}}" style="width: 100%; display: flex; align-items: baseline; gap: 8px; padding: 8px 0; min-height: 44px; background: none; border: 0; font: inherit; color: #3A2716; text-align: left; cursor: pointer">
            <span aria-hidden="true" style="flex: none; align-self: center; width: 24px; height: 24px; border-radius: 12px; border: 1.5px solid {{{{ i.ring }}}}; background: {{{{ i.fill }}}}; color: #FBF1DC; display: flex; align-items: center; justify-content: center">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{{{{ i.mark }}}}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h2l2 11h11l2-8H6.5"></path><circle cx="9" cy="20" r="1"></circle><circle cx="17" cy="20" r="1"></circle></svg>
            </span>
            <span style="display: flex; flex-direction: column; min-width: 0">
              <span style="font-size: 17px">{{{{ i.name }}}}</span>
              <sc-if value="{{{{ i.subNote }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="font-size: 14px; font-style: italic; color: #8E2F23">{{{{ i.subNote }}}}</span></sc-if>
            </span>
            <span aria-hidden="true" style="flex: 1; min-width: 12px; border-bottom: 1px dotted #A8865A; transform: translateY(-4px)"></span>
            <span style="text-align: right; flex: none; max-width: 45%">
              <span style="display: block; font-size: 17px; font-weight: 600">{{{{ i.amount }}}}</span>
              <sc-if value="{{{{ i.orig }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="display: block; font-size: 13px; font-style: italic; color: #6B5137">was {{{{ i.orig }}}}</span></sc-if>
            </span>
          </button>
          </li>
        </sc-for>
      </ul>
      <h2 style="margin: 8px 0 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">Directions</h2>
      <ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px">
        <sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="5">
          <li style="display: flex; gap: 12px">
            <span style="flex: none; width: 34px; font-family: 'Playfair Display', serif; font-style: italic; font-size: 24px; line-height: 1.1; color: #8E2F23">{{{{ s.n }}}}</span>
            <span style="display: flex; flex-direction: column; gap: 6px">
              <span style="font-size: 17px; line-height: 1.5">{{{{ s.text }}}}</span>
              <sc-if value="{{{{ s.timerText }}}}" hint-placeholder-val="{{{{ false }}}}">
                <span style="align-self: flex-start; font-size: 14px; font-style: italic; padding: 2px 10px; border: 1px solid #4F6136; border-radius: 12px; color: #3E4D2A">Timer · {{{{ s.timerText }}}}</span>
              </sc-if>
            </span>
          </li>
        </sc-for>
      </ol>
      <h2 style="margin: 8px 0 0; font-family: 'Playfair Display', serif; font-size: 22px; font-variant: small-caps; letter-spacing: 1px">Notes</h2>
      <label style="display: block">
        <span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Notes</span>
        <textarea onChange="{{{{ onNotes }}}}" placeholder="Your notes…" style="width: 100%; height: 112px; box-sizing: border-box; padding: 0 4px; border: 0; background: repeating-linear-gradient(transparent 0 27px, #D9C6A2 27px 28px); line-height: 28px; font-family: 'EB Garamond', serif; font-size: 17px; font-style: italic; color: #3A2716; resize: none; outline: none">{{{{ r.notes }}}}</textarea>
      </label>
      <button type="button" onClick="{{{{ del }}}}" style="align-self: center; min-height: 44px; margin-top: 6px; background: none; border: 0; font: inherit; font-size: 15px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">{{{{ delLabel }}}}</button>
    </div>
  </div>
  <div style="padding: 12px 22px 24px; border-top: 1px solid #C9AE84; background: #EFE2C3; position: relative; z-index: 6">
    <a href="Cook.dc.html" style="{BTN}; font-size: 19px; letter-spacing: 1px">Cook</a>
  </div>
  </sc-if>
''' + overlay(10) + tail(GO + r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { confirmDel: false, catOpen: false }; }
  onShow() { this.state = { confirmDel: false, catOpen: false }; }
  renderVals() {
    const r = RB.current();
    if (!r) return { none: true, some: false };
    const roman = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x', 'xi', 'xii'];
    const fmtT = s => s >= 3600 ? Math.floor(s / 3600) + ' h ' + (Math.round(s % 3600 / 60) ? Math.round(s % 3600 / 60) + ' min' : '') : Math.round(s / 60) + ' min';
    const meta = [];
    if (r.minutes) meta.push({ t: r.minutes + ' min' });
    if (r.servings) meta.push({ t: r.servings + ' portions' });
    meta.push({ t: r.ingredients.length + ' ingredients' });
    return {
      none: false, some: true, r, art: RB_ingredientArt(r), hasUrl: !!r.url, metaList: meta,
      ing: r.ingredients.map((i, k) => {
        const on = RB.onList(r, k);
        return { name: i.name, amount: i.amount || '', orig: i.orig || '', subNote: i.subNote || '', pressed: on ? 'true' : 'false',
          ring: on ? '#8E2F23' : '#A8865A', fill: on ? '#8E2F23' : 'transparent', mark: on ? '#FBF1DC' : '#A8865A',
          toggle: () => { RB.toggleItem(r, k); this.forceUpdate(); } };
      }),
      allLabel: r.ingredients.every((i, k) => RB.onList(r, k)) ? 'Remove all' : 'Add all',
      toggleAll: () => { RB.addAll(r, !r.ingredients.every((i, k) => RB.onList(r, k))); this.forceUpdate(); },
      steps: r.steps.map((s, k) => ({ n: roman[k] || String(k + 1), text: s.text, timerText: s.timer ? fmtT(s.timer) : '' })),
      catOpen: !!this.state.catOpen, catOpenS: this.state.catOpen ? 'true' : 'false', toggleCat: () => this.setState({ catOpen: !this.state.catOpen }),
      cats: RB.CATS.map(c => ({ n: c, on: c === r.cat ? 'true' : 'false', bg: c === r.cat ? '#3A2716' : 'transparent', fg: c === r.cat ? '#F6E8C8' : '#3A2716',
        pick: () => { r.cat = c; this.state.catOpen = false; RB.update(r); } })),
      onNotes: e => { r.notes = e.target.value; RB.save(); },
      delLabel: this.state.confirmDel ? 'Tap again to remove it' : 'Remove from my book',
      del: () => { if (!this.state.confirmDel) { this.setState({ confirmDel: true }); return; } RB.remove(r.id); go('Main'); }
    };
  }
}""")

# ---------------------------------------------------------------- Cook
anim_markup = f'      <svg width="0" height="0" aria-hidden="true" style="position: absolute">{FILTERS}</svg>\n'
for k, svg in ANIM.items():
    anim_markup += f'''      <sc-if value="{{{{ a_{k} }}}}" hint-placeholder-val="{{{{ false }}}}">
        <svg class="art" viewBox="0 0 220 130" width="300" height="177" role="img" aria-label="{k} animation">{paint(svg, '#D9B46A', 110, 70, 100, 50)}</svg>
      </sc-if>
'''
files['Cook.dc.html'] = head('Cook mode', COOKCSS) + ROOT + f'''  <div style="padding: 18px 18px 0 12px; display: flex; align-items: center; justify-content: space-between">
    <a href="Recipe.dc.html" style="height: 44px; padding: 0 12px; display: flex; align-items: center; gap: 6px; color: #3A2716; text-decoration: none; font-size: 17px; font-style: italic">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>Close</a>
    <span style="font-size: 15px; font-style: italic; color: #6B5137; padding-right: 8px; max-width: 220px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{{{ title }}}}</span>
  </div>
  <sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}"><p style="padding: 30px; font-size: 18px">This recipe has no steps to cook along with.</p></sc-if>
  <sc-if value="{{{{ some }}}}" hint-placeholder-val="{{{{ true }}}}">
  <div style="padding: 6px 28px 0">
    <div style="display: flex; gap: 6px">
      <sc-for list="{{{{ bars }}}}" as="b" hint-placeholder-count="6"><span style="flex: 1; height: 3px; background: {{{{ b.c }}}}"></span></sc-for>
    </div>
    <p style="margin: 12px 0 0; {SC}">Step {{{{ n }}}} of {{{{ total }}}}</p>
    <sc-if value="{{{{ hasOther }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px">
        <sc-for list="{{{{ others }}}}" as="o" hint-placeholder-count="1">
          <button type="button" onClick="{{{{ o.jump }}}}" style="min-height: 36px; padding: 0 12px; border-radius: 18px; border: 1px solid {{{{ o.bd }}}}; background: {{{{ o.bg }}}}; color: {{{{ o.fg }}}}; font: inherit; font-size: 15px; font-style: italic; font-variant-numeric: tabular-nums; cursor: pointer">{{{{ o.label }}}}</button>
        </sc-for>
      </div>
    </sc-if>
  </div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 6px 28px 10px; display: flex; flex-direction: column; gap: 14px">
    <p style="margin: 0; font-family: 'Playfair Display', serif; font-size: 24px; font-weight: 600; line-height: 1.3">{{{{ text }}}}</p>
    <sc-if value="{{{{ hasIng }}}}" hint-placeholder-val="{{{{ true }}}}">
      <p style="margin: 0; font-size: 17px; font-style: italic; color: #6B5137">{{{{ ingText }}}}</p>
    </sc-if>
    <sc-if value="{{{{ hasTimer }}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="padding: 10px 16px; {CARD}; display: flex; align-items: center; justify-content: space-between; gap: 12px">
        <div>
          <div style="font-size: 15px; font-style: italic; color: #6B5137">Timer</div>
          <div style="font-family: 'Playfair Display', serif; font-size: 40px; font-weight: 700; font-variant-numeric: tabular-nums; line-height: 1.1">{{{{ clock }}}}</div>
        </div>
        <button type="button" onClick="{{{{ toggle }}}}" style="padding: 0 22px; {BTN}">{{{{ btn }}}}</button>
      </div>
    </sc-if>
    <div style="align-self: center; display: flex; flex-direction: column; align-items: center; gap: 2px">
{anim_markup}      <span style="font-family: 'Pinyon Script', cursive; font-size: 22px; color: #8E2F23">{{{{ actLabel }}}}</span>
    </div>
  </div>
  <div style="padding: 10px 26px 26px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; position: relative; z-index: 6">
    <button type="button" onClick="{{{{ prev }}}}" style="{BTN2}; height: 58px">Back</button>
    <button type="button" onClick="{{{{ next }}}}" style="{BTN}; height: 58px">{{{{ nextLabel }}}}</button>
  </div>
  </sc-if>
''' + overlay(10) + tail(GO + r"""class Component extends DCLogic {
  // timers keep running when you move to another step, and keep the right time if the screen locks
  constructor(props) { super(props); this.state = { s: 0, rid: null, timers: {} }; }
  onShow() { const r = RB.current(); if (!r || r.id !== this.state.rid) { this.stop(); this.state = { s: 0, rid: r && r.id, timers: {} }; } this.tick(); }
  componentWillUnmount() { this.stop(); }
  stop() { clearInterval(this.iv); this.iv = null; }
  tick() {
    const ts = this.state.timers, running = Object.keys(ts).some(k => ts[k].endAt);
    if (running && !this.iv) this.iv = setInterval(() => this.check(), 500);
    if (!running) this.stop();
  }
  left(t, total) { if (!t) return total; if (t.endAt) return Math.max(0, Math.ceil((t.endAt - Date.now()) / 1000)); return t.paused != null ? t.paused : total; }
  check() {
    const ts = this.state.timers; let rang = false;
    Object.keys(ts).forEach(k => { const t = ts[k]; if (t.endAt && t.endAt <= Date.now()) { t.endAt = null; t.paused = 0; t.done = true; rang = true; } });
    if (rang) this.ring();
    this.tick(); this.forceUpdate();
  }
  ring() {
    try { navigator.vibrate && navigator.vibrate([400, 200, 400, 200, 400]); } catch (e) {}
    try {
      const A = window.AudioContext || window.webkitAudioContext; if (!A) return;
      const ctx = this.ac || (this.ac = new A()); if (ctx.state === 'suspended') ctx.resume();
      [0, 0.45, 0.9].forEach(d => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = 880;
        g.gain.setValueAtTime(0.0001, ctx.currentTime + d); g.gain.exponentialRampToValueAtTime(0.4, ctx.currentTime + d + 0.03); g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + d + 0.35);
        o.connect(g); g.connect(ctx.destination); o.start(ctx.currentTime + d); o.stop(ctx.currentTime + d + 0.4); });
    } catch (e) {}
  }
  go(d, total) {
    if (d > 0 && this.state.s === total - 1) { this.stop(); this.state = { s: 0, rid: null, timers: {} }; go('Main'); return; }
    this.setState({ s: Math.max(0, Math.min(total - 1, this.state.s + d)) });
  }
  toggle(i, total) {
    const ts = this.state.timers, t = ts[i] || (ts[i] = {});
    // unlock sound on the first tap, so the alarm can play later
    try { const A = window.AudioContext || window.webkitAudioContext; if (A && !this.ac) this.ac = new A(); if (this.ac && this.ac.state === 'suspended') this.ac.resume(); } catch (e) {}
    if (t.endAt) { t.paused = this.left(t, total); t.endAt = null; }
    else { const l = t.paused > 0 ? t.paused : total; t.endAt = Date.now() + l * 1000; t.paused = null; t.done = false; }
    this.tick(); this.forceUpdate();
  }
  clock(left) { const hh = Math.floor(left / 3600), mm = Math.floor(left % 3600 / 60), ss = left % 60; return (hh ? hh + ':' + String(mm).padStart(2, '0') : String(mm).padStart(2, '0')) + ':' + String(ss).padStart(2, '0'); }
  renderVals() {
    const r = RB.current();
    if (!r || !r.steps.length) return { none: true, some: false, title: r ? r.title : '' };
    const st = r.steps, s = Math.min(this.state.s, st.length - 1), cur = st[s];
    const ts = this.state.timers, t = ts[s], left = this.left(t, cur.timer || 0);
    const lower = cur.text.toLowerCase();
    const GEN = /^(?:fresh|large|small|medium|ground|whole|dried|chopped|sliced|minced|grated|melted|plain|white|black|green|sweet|extra|virgin|olive|baking|powder|sauce|thigh|breast|fillet|leaves?|stock|water)$/;
    const used = r.ingredients.filter(i => i.amount && i.key && i.key.split(' ').some(w => w.length > 2 && !GEN.test(w) && new RegExp('(^|[^\\p{L}])' + w.replace(/[.*+?^${}()|[\]\\]/g, '') + '(?:e?s)?(?![\\p{L}])', 'iu').test(lower)));
    const roman = n => ['i','ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii','xiv','xv'][n] || String(n + 1);
    const others = Object.keys(ts).map(Number).filter(k => k !== s && k < st.length && (ts[k].endAt || ts[k].done || ts[k].paused > 0)).map(k => {
      const tk = ts[k], done = tk.done && !tk.endAt;
      return { label: 'Step ' + roman(k) + ' · ' + (done ? 'time’s up!' : this.clock(this.left(tk, st[k].timer || 0)) + (tk.endAt ? '' : ' paused')),
        bg: done ? '#8E2F23' : 'transparent', fg: done ? '#FBF1DC' : '#3A2716', bd: done ? '#8E2F23' : '#8A6A45', jump: () => this.setState({ s: k }) };
    });
    return {
      none: false, some: true, title: r.title, n: s + 1, total: st.length, text: cur.text,
      bars: st.map((_, i) => ({ c: i <= s ? '#8E2F23' : '#D2BE98' })),
      hasIng: used.length > 0, ingText: used.map(i => i.name.split(',')[0] + ' ' + i.amount).join(' · '),
      hasTimer: !!cur.timer,
      clock: t && t.done && !t.endAt ? 'Time’s up!' : this.clock(left),
      btn: t && t.endAt ? 'Pause' : (t && t.done ? 'Again' : (t && t.paused > 0 ? 'Resume' : 'Start')),
      toggle: () => this.toggle(s, cur.timer), hasOther: others.length > 0, others,
      a_whisk: cur.act === 'whisk', a_rest: cur.act === 'rest', a_heat: cur.act === 'heat', a_pour: cur.act === 'pour', a_oven: cur.act === 'oven',
      actLabel: cur.actLabel || '',
      prev: () => this.go(-1, st.length), next: () => this.go(1, st.length), nextLabel: s === st.length - 1 ? 'Done' : 'Next'
    };
  }
}""")

# ---------------------------------------------------------------- Shopping
files['Shopping.dc.html'] = head('Shopping list') + ROOT + f'''  <div style="padding: 30px 26px 4px">
    <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">for the market</div>
    <div style="display: flex; align-items: center; justify-content: space-between">
      <h1 style="{H1}; font-size: 30px">Shopping List</h1>
      <sc-if value="{{{{ some }}}}" hint-placeholder-val="{{{{ false }}}}">
        <button type="button" onClick="{{{{ share }}}}" aria-label="Share the list" style="width: 44px; height: 44px; border-radius: 22px; border: 1px solid #A8865A; background: transparent; color: #3A2716; display: flex; align-items: center; justify-content: center; cursor: pointer">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"></path></svg>
        </button>
      </sc-if>
    </div>
  </div>
  <div style="padding: 4px 26px 6px">{ORN}</div>
  <sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ false }}}}">
    <p style="margin: 10px 26px; font-size: 17px; line-height: 1.5; color: #6B5137">Your list is empty. Open a recipe and tap the ingredients you need to buy. The same ingredient from different recipes is added together here.</p>
  </sc-if>
  <sc-if value="{{{{ some }}}}" hint-placeholder-val="{{{{ true }}}}">
    <p style="margin: 0; padding: 0 26px 8px; font-size: 15px; font-style: italic; color: #6B5137">{{{{ summary }}}}</p>
    <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 16px; margin-bottom: 92px; display: flex; flex-direction: column; gap: 14px">
      <sc-for list="{{{{ groups }}}}" as="g" hint-placeholder-count="3">
        <section>
          <h2 style="margin: 0 0 2px; font-family: 'Playfair Display', serif; font-size: 19px; font-style: italic; font-weight: 600; color: #8E2F23">{{{{ g.name }}}}</h2>
          <ul style="list-style: none; margin: 0; padding: 0">
            <sc-for list="{{{{ g.items }}}}" as="i" hint-placeholder-count="3">
              <li style="border-bottom: 1px solid #D9C6A2; display: flex; align-items: center">
                <label style="flex: 1; display: flex; align-items: center; gap: 12px; padding: 8px 0; min-height: 44px; box-sizing: border-box; cursor: pointer; min-width: 0">
                  <input type="checkbox" checked="{{{{ i.done }}}}" onChange="{{{{ i.toggle }}}}" style="flex: none; width: 20px; height: 20px; accent-color: #8E2F23">
                  <span style="flex: 1; display: flex; flex-direction: column; opacity: {{{{ i.op }}}}; min-width: 0">
                    <span style="font-size: 17px; text-decoration: {{{{ i.deco }}}}">{{{{ i.n }}}}</span>
                    <span style="font-size: 14px; font-style: italic; color: #6B5137">{{{{ i.from }}}}</span>
                  </span>
                  <span style="font-size: 17px; font-weight: 600; text-align: right; max-width: 38%; opacity: {{{{ i.op }}}}">{{{{ i.a }}}}</span>
                </label>
                <button type="button" onClick="{{{{ i.remove }}}}" aria-label="Remove {{{{ i.n }}}}" style="flex: none; width: 40px; height: 44px; background: none; border: 0; color: #8E2F23; font-size: 22px; cursor: pointer">×</button>
              </li>
            </sc-for>
          </ul>
        </section>
      </sc-for>
      <div style="display: flex; justify-content: center; gap: 20px">
        <button type="button" onClick="{{{{ clearDone }}}}" style="min-height: 44px; background: none; border: 0; font: inherit; font-size: 15px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">Remove ticked</button>
        <button type="button" onClick="{{{{ clearAll }}}}" style="min-height: 44px; background: none; border: 0; font: inherit; font-size: 15px; font-style: italic; color: #8E2F23; text-decoration: underline; cursor: pointer">{{{{ clearLabel }}}}</button>
      </div>
    </div>
  </sc-if>
''' + overlay(86) + nav('Shopping.dc.html') + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { confirmClear: false }; }
  onShow() { this.state = { confirmClear: false }; }
  renderVals() {
    const db = RB.db, list = db.shop.items;
    if (!list.length) return { empty: true, some: false };
    const AISLE = [
      ['Fruit & vegetables', /onion|garlic|tomato|potato|carrot|pepper(?! flake)|lettuce|spinach|cucumber|zucchini|courgette|mushroom|banana|apple|lemon|lime|orange|berr|herb|parsley|cilantro|basil|dill|mint|ginger|avocado|cabbage|broccoli|celery|leek|chili|aubergine|eggplant|corn|pea\b|kale|scallion|spring onion|кромид|лук|домат|компир|морков|пиперк/],
      ['Meat & fish', /chicken|beef|pork|lamb|turkey|bacon|ham|sausage|mince|salmon|tuna|fish|shrimp|prawn|meat|месо|пилешк|риба/],
      ['Dairy & eggs', /milk|cream|butter|cheese|yogurt|yoghurt|egg|kefir|parmesan|feta|ricotta|mascarpone|urda|кашкавал|сирење|млеко|јајц|путер|павлака/],
      ['Baking & dry goods', /flour|sugar|baking|yeast|cocoa|chocolate|vanilla|oat|rice|pasta|noodle|spaghetti|fettuccine|penne|lentil|quinoa|breadcrumb|nut|almond|walnut|seed|raisin|cornstarch|honey|syrup|брашно|шеќер|ориз/],
      ['Spices & pantry', /salt|pepper|cumin|paprika|cinnamon|oregano|thyme|spice|seasoning|oil|vinegar|sauce|stock|broth|mustard|ketchup|mayo|paste|can|сол|масло|оцет/]
    ];
    const items = {};
    list.forEach(i => {
      const it = items[i.key] || (items[i.key] = { key: i.key, name: i.name, sums: {}, other: [], from: [] });
      if (it.from.indexOf(i.from) < 0) it.from.push(i.from);
      if (i.value != null && i.unit) {
        let u = i.unit, v = i.value;
        if (u === 'kg') { u = 'g'; v *= 1000; } if (u === 'l') { u = 'ml'; v *= 1000; }
        it.sums[u] = (it.sums[u] || 0) + v;
      } else if (i.amount) it.other.push(i.amount);
    });
    const fmtSum = (u, v) => {
      if (u === 'g' && v >= 1000) return Math.round(v / 100) / 10 + ' kg';
      if (u === 'ml' && v >= 1000) return Math.round(v / 100) / 10 + ' l';
      if (u === 'pcs') return String(Math.round(v * 4) / 4);
      return Math.round(v * 10) / 10 + ' ' + u + (['clove', 'can', 'pack', 'slice', 'pinch', 'bunch', 'sprig', 'piece', 'handful'].indexOf(u) >= 0 && v > 1 ? 's' : '');
    };
    const groups = {};
    Object.values(items).forEach(it => {
      const g = (AISLE.find(a => a[1].test(it.key)) || ['Other'])[0], done = !!db.shop.done[it.key];
      (groups[g] = groups[g] || []).push({
        n: it.name, a: Object.keys(it.sums).map(u => fmtSum(u, it.sums[u])).concat(it.other).join(' + '),
        from: it.from.join(', '), done, op: done ? '0.72' : '1', deco: done ? 'line-through' : 'none',
        toggle: () => { if (done) delete db.shop.done[it.key]; else db.shop.done[it.key] = 1; RB.save(); this.forceUpdate(); },
        remove: () => { RB.removeItems(it.key); this.forceUpdate(); }
      });
    });
    const order = AISLE.map(a => a[0]).concat(['Other']);
    const n = Object.keys(items).length, recs = {}; list.forEach(i => { recs[i.from] = 1; });
    const rc = Object.keys(recs).length;
    return {
      empty: false, some: true,
      summary: n + (n === 1 ? ' item' : ' items') + ' from ' + rc + (rc === 1 ? ' recipe' : ' recipes'),
      groups: order.filter(k => groups[k]).map(k => ({ name: k, items: groups[k] })),
      clearDone: () => { Object.keys(db.shop.done).forEach(k => RB.removeItems(k)); this.forceUpdate(); },
      clearLabel: this.state.confirmClear ? 'Tap again to clear' : 'Clear the list',
      clearAll: () => { if (!this.state.confirmClear) { this.setState({ confirmClear: true }); return; } db.shop.items = []; db.shop.done = {}; RB.save(); this.setState({ confirmClear: false }); },
      share: () => {
        const lines = ['Shopping list (Tastique)'];
        order.filter(k => groups[k]).forEach(k => { lines.push('', k + ':'); groups[k].filter(i => !i.done).forEach(i => lines.push('• ' + i.n + (i.a ? ' — ' + i.a : ''))); });
        RB.shareText(lines.join('\n'));
      }
    };
  }
}""")

# ---------------------------------------------------------------- Settings
files['Settings.dc.html'] = head('Settings and backup') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Main.dc.html', 'Back to recipes')}</div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 28px; display: flex; flex-direction: column; gap: 20px">
    <div>
      <h1 style="{H1}; font-size: 30px">Settings</h1>
      <div style="margin-top: 6px">{ORN}</div>
    </div>
    <section style="display: flex; flex-direction: column; gap: 4px">
      <h2 style="margin: 0; {SC}">Connected accounts</h2>
      <p style="margin: 0 0 4px; font-size: 15px; font-style: italic; color: #6B5137">Log in once so Tastique can read posts the way you see them. Your password goes only to that app.</p>
      <sc-for list="{{{{ accounts }}}}" as="a" hint-placeholder-count="3">
        <div style="display: flex; align-items: center; gap: 10px; padding: 10px 0; border-bottom: 1px solid #D9C6A2">
          <span style="flex: 1; display: flex; flex-direction: column">
            <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">{{{{ a.id }}}}</span>
            <span style="font-size: 14px; font-style: italic; color: {{{{ a.color }}}}">{{{{ a.status }}}}</span>
          </span>
          <button type="button" onClick="{{{{ a.act }}}}" style="height: 40px; padding: 0 14px; border-radius: 4px; border: 1px solid #8A6A45; background: {{{{ a.bg }}}}; color: {{{{ a.fg }}}}; font: inherit; font-size: 15px; cursor: pointer">{{{{ a.label }}}}</button>
        </div>
      </sc-for>
    </section>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; {SC}">Appearance</h2>
      <div role="radiogroup" aria-label="Appearance" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px">
        <sc-for list="{{{{ themes }}}}" as="t" hint-placeholder-count="3">
          <button type="button" role="radio" aria-checked="{{{{ t.on }}}}" onClick="{{{{ t.pick }}}}" style="height: 44px; border-radius: 3px; border: 1px solid #8A6A45; background: {{{{ t.bg }}}}; color: {{{{ t.fg }}}}; font-family: 'Playfair Display', serif; font-size: 15px; font-style: italic; cursor: pointer">{{{{ t.label }}}}</button>
        </sc-for>
      </div>
      <p style="margin: 0; font-size: 15px; font-style: italic; color: #6B5137">Dark turns the pages to a night-time book. Phone setting follows your Samsung’s dark mode.</p>
    </section>
    <section style="display: flex; flex-direction: column; gap: 6px">
      <h2 style="margin: 0; {SC}">Units</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.45"><strong>Metric only.</strong> Grams, millilitres and °C. Cups, spoons, ounces, pounds, inches and °F are always converted; a pinch stays a pinch.</p>
    </section>
    <section style="display: flex; flex-direction: column; gap: 2px">
      <h2 style="margin: 0; {SC}">Chapters</h2>
      <ul style="list-style: none; margin: 0; padding: 0">
        <sc-for list="{{{{ chapters }}}}" as="c" hint-placeholder-count="4">
          <li style="display: flex; justify-content: space-between; padding: 10px 0; font-size: 17px; border-bottom: 1px solid #D9C6A2"><span>{{{{ c.n }}}}</span><span style="font-style: italic; color: #6B5137">{{{{ c.c }}}}</span></li>
        </sc-for>
      </ul>
    </section>
    <section style="display: flex; flex-direction: column; gap: 10px">
      <h2 style="margin: 0; {SC}">Backup</h2>
      <p style="margin: 0; font-size: 17px; line-height: 1.45">Your book lives on this phone. Make a copy to keep it safe or move it to a new phone.</p>
      <button type="button" onClick="{{{{ doExport }}}}" style="{BTN}">Make a backup copy</button>
      <sc-if value="{{{{ showExport }}}}" hint-placeholder-val="{{{{ false }}}}">
        <p style="margin: 0; font-size: 15px; font-style: italic; color: #6B5137">Select all of this text, copy it and keep it in your notes or email it to yourself.</p>
        <textarea readonly style="height: 120px; box-sizing: border-box; padding: 8px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font-family: monospace; font-size: 12px">{{{{ exportText }}}}</textarea>
      </sc-if>
      <button type="button" onClick="{{{{ toRestore }}}}" style="{BTN2}">Restore from a copy</button>
      <sc-if value="{{{{ showRestore }}}}" hint-placeholder-val="{{{{ false }}}}">
        <textarea onChange="{{{{ onRestore }}}}" placeholder="Paste your backup text here…" style="height: 120px; box-sizing: border-box; padding: 8px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font-family: monospace; font-size: 12px"></textarea>
        <button type="button" onClick="{{{{ restore }}}}" style="{BTN}">Restore</button>
      </sc-if>
      <span style="font-size: 15px; font-style: italic; color: #6B5137">{{{{ msg }}}}</span>
    </section>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; {SC}">Updates</h2>
      <button type="button" onClick="{{{{ checkUpd }}}}" style="{BTN2}">{{{{ updLabel }}}}</button>
      <sc-if value="{{{{ updHasMsg }}}}" hint-placeholder-val="{{{{ false }}}}">
        <span role="status" style="font-size: 15px; font-style: italic; color: {{{{ updColor }}}}">{{{{ updMsg }}}}</span>
      </sc-if>
      <sc-if value="{{{{ updHasNotes }}}}" hint-placeholder-val="{{{{ false }}}}">
        <span style="font-size: 15px; color: #3A2716; white-space: pre-line">{{{{ updNotes }}}}</span>
      </sc-if>
      <sc-if value="{{{{ updCanInstall }}}}" hint-placeholder-val="{{{{ false }}}}">
        <button type="button" onClick="{{{{ installUpd }}}}" style="{BTN}">Download and install</button>
      </sc-if>
      <sc-if value="{{{{ updShowBar }}}}" hint-placeholder-val="{{{{ false }}}}">
        <div role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{{{{ updPct }}}}" style="height: 8px; border: 1px solid #8A6A45; border-radius: 4px; overflow: hidden; background: #FBF4E2">
          <div style="height: 100%; width: {{{{ updPct }}}}%; background: #8E2F23"></div>
        </div>
      </sc-if>
    </section>
    <section style="display: flex; flex-direction: column; gap: 8px">
      <h2 style="margin: 0; {SC}">Start over</h2>
      <button type="button" onClick="{{{{ wipe }}}}" style="{BTN2}; color: #8E2F23; border-color: #8E2F23">{{{{ wipeLabel }}}}</button>
    </section>
    <div style="text-align: center">
      <p style="margin: 0; font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23">Tastique</p>
      <p style="margin: 0; font-size: 14px; font-style: italic; color: #6B5137">{{{{ versionText }}}}</p>
    </div>
  </div>
''' + overlay(10) + tail(r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = { showExport: false, showRestore: false, restoreText: '', msg: '', confirmWipe: false }; this.upd = { st: 'idle' }; }
  onShow() { this.state = { showExport: false, showRestore: false, restoreText: '', msg: '', confirmWipe: false }; if (this.upd.st !== 'downloading' && this.upd.st !== 'permission') this.upd = { st: 'idle' }; }
  setUpd(u) { this.upd = Object.assign({}, this.upd, u); this.forceUpdate(); }
  checkUpd() {
    if (this.upd.st === 'checking' || this.upd.st === 'downloading') return;
    this.setUpd({ st: 'checking', msg: '', info: null });
    RB.checkUpdate().then(info => {
      if (info.newer) this.setUpd({ st: 'available', info });
      else this.setUpd({ st: 'latest', info });
    }, () => this.setUpd({ st: 'error', msg: 'I couldn’t reach the update page. Check that you’re online and try again.' }));
  }
  installUpd() {
    const info = this.upd.info; if (!info || !info.apk) return;
    this.setUpd({ st: 'downloading', pct: 0 });
    RB.installUpdate(info.apk, p => { if (p === 'permission') this.setUpd({ st: 'permission' }); else this.setUpd({ st: 'downloading', pct: p }); })
      .then(() => this.setUpd({ st: 'installing' }), e => this.setUpd({ st: 'error', msg: e.message }));
  }
  renderVals() {
    const rs = RB.recipes();
    return {
      accounts: RB.ACCOUNTS.map(a => {
        const on = RB.connected(a.id);
        return { id: a.id, status: !RB.NATIVE ? 'Available in the phone app' : on ? 'Connected' : a.note, color: on ? '#4F6136' : '#6B5137',
          label: on ? 'Log out' : 'Connect', bg: on ? 'transparent' : '#3A2716', fg: on ? '#3A2716' : '#F6E8C8',
          act: () => { if (!RB.NATIVE) return; if (on) RB.disconnect(a.id); else RB.connect(a.id, () => this.forceUpdate()); } };
      }),
      ...(() => {
        const u = this.upd, v = RB.appVersion(), info = u.info;
        const M = {
          idle: '', checking: 'Checking…',
          latest: 'You have the newest version' + (v ? ' (' + v + ')' : '') + '.',
          available: info ? 'Version ' + info.name + ' is ready' + (v ? ' (you have ' + v + ')' : '') + '.' : '',
          downloading: 'Downloading' + (u.pct >= 0 ? ' ' + (u.pct || 0) + '%' : '…'),
          permission: 'Android needs your OK once: switch on “Allow from this source” for Tastique, then come back. The update carries on by itself.',
          installing: 'Tap Update in the window that opened. Your recipes stay.',
          error: u.msg || 'Something went wrong.'
        };
        return {
          updLabel: u.st === 'checking' ? 'Checking…' : 'Check for updates', updBusy: u.st === 'checking' || u.st === 'downloading',
          updMsg: M[u.st] || '', updHasMsg: !!M[u.st], updColor: u.st === 'error' ? '#8E2F23' : (u.st === 'available' ? '#4F6136' : '#6B5137'),
          updNotes: u.st === 'available' && info && info.notes ? info.notes : '', updHasNotes: !!(u.st === 'available' && info && info.notes),
          updCanInstall: u.st === 'available', updShowBar: u.st === 'downloading', updPct: Math.max(0, u.pct || 0),
          checkUpd: () => this.checkUpd(), installUpd: () => this.installUpd(),
          versionText: 'version ' + (v || '0.9')
        };
      })(),
      themes: [['light', 'Light'], ['dark', 'Dark'], ['auto', 'Phone setting']].map(([v, label]) => {
        const on = RB.theme() === v;
        return { label, on: on ? 'true' : 'false', bg: on ? '#3A2716' : 'transparent', fg: on ? '#F6E8C8' : '#3A2716', pick: () => { RB.setTheme(v); this.forceUpdate(); } };
      }),
      chapters: RB.CATS.map(c => ({ n: c, c: rs.filter(r => r.cat === c).length })),
      doExport: () => this.setState({ showExport: true, showRestore: false, msg: rs.length + (rs.length === 1 ? ' recipe' : ' recipes') + ' in this copy' }),
      showExport: this.state.showExport, exportText: this.state.showExport ? RB.exportJson() : '',
      toRestore: () => this.setState({ showRestore: true, showExport: false, msg: '' }), showRestore: this.state.showRestore,
      onRestore: e => { this.state.restoreText = e.target.value; },
      restore: () => { try { const n = RB.importJson(this.state.restoreText); this.setState({ msg: n ? (n === 1 ? '1 recipe restored' : n + ' recipes restored') : 'Those recipes are already in your book.', showRestore: false }); } catch (e) { this.setState({ msg: 'That text isn’t a Tastique backup. Copy the whole backup text and try again.' }); } },
      msg: this.state.msg,
      wipeLabel: this.state.confirmWipe ? 'Tap again to delete every recipe' : 'Delete all recipes',
      wipe: () => {
        if (!this.state.confirmWipe) { this.setState({ confirmWipe: true }); return; }
        RB.db.recipes = []; RB.db.shop = { ids: [], done: {} }; RB.db.current = null; RB.save();
        this.setState({ confirmWipe: false, msg: 'All recipes deleted' });
      }
    };
  }
}""")


# ---------------------------------------------------------------- Write your own
FIELD = 'box-sizing: border-box; width: 100%; padding: 10px 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2; font: inherit; font-size: 17px; color: #3A2716'
LINED = 'box-sizing: border-box; width: 100%; padding: 0 12px; border: 1px solid #8A6A45; border-radius: 4px; background: #FBF4E2 repeating-linear-gradient(transparent 0 27px, #D9C6A2 27px 28px); font: inherit; font-size: 17px; line-height: 28px; resize: none; color: #3A2716'
files['Write.dc.html'] = head('Write your own recipe') + ROOT + f'''  <div style="padding: 18px 16px 0; display: flex">{BACK('Share.dc.html')}</div>
  <div style="flex: 1; overflow-y: auto; scrollbar-width: none; padding: 0 26px 16px; display: flex; flex-direction: column; gap: 16px">
    <div>
      <div style="font-family: 'Pinyon Script', cursive; font-size: 26px; color: #8E2F23; line-height: 1">in your own words</div>
      <h1 style="{H1}; font-size: 30px">Write a Recipe</h1>
      <div style="margin-top: 8px">{ORN}</div>
    </div>
    <div style="padding: 12px 14px; {CARD}; display: flex; flex-direction: column; gap: 8px">
      <span style="font-family: 'Playfair Display', serif; font-size: 17px; font-weight: 600">Have the whole recipe as text?</span>
      <span style="font-size: 15px; font-style: italic; color: #6B5137">Paste it here and I’ll sort it into ingredients and steps below. Check them, then save.</span>
      <textarea onChange="{{{{ onAll }}}}" placeholder="Paste the whole recipe…" style="{LINED}; height: 140px">{{{{ all }}}}</textarea>
      <button type="button" onClick="{{{{ split }}}}" style="{BTN2}">Sort it into the boxes below</button>
      <sc-if value="{{{{ splitMsg }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="font-size: 15px; font-style: italic; color: #4F6136">{{{{ splitMsg }}}}</span></sc-if>
    </div>
    <label style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Name</span>
      <input type="text" value="{{{{ title }}}}" onChange="{{{{ onTitle }}}}" placeholder="Your name for this recipe, e.g. Grandma’s pita" style="{FIELD}">
    </label>
    <div style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Chapter</span>
      <div style="display: flex; flex-wrap: wrap; gap: 6px">
        <sc-for list="{{{{ cats }}}}" as="c" hint-placeholder-count="5">
          <button type="button" onClick="{{{{ c.pick }}}}" aria-pressed="{{{{ c.pressed }}}}" style="height: 38px; padding: 0 12px; border-radius: 3px; border: 1px solid #8A6A45; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}}; font-family: 'Playfair Display', serif; font-size: 15px; font-style: italic; cursor: pointer">{{{{ c.c }}}}</button>
        </sc-for>
      </div>
    </div>
    <label style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Total time in minutes (optional)</span>
      <input type="number" inputmode="numeric" value="{{{{ minutes }}}}" onChange="{{{{ onMinutes }}}}" placeholder="45" style="{FIELD}; width: 120px">
    </label>
    <label style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Ingredients</span>
      <span style="font-size: 15px; font-style: italic; color: #6B5137">One per line. Cups and spoons are fine, they’ll be converted.</span>
      <textarea onChange="{{{{ onIng }}}}" placeholder="500 g flour&#10;2 eggs&#10;1 cup milk" style="{LINED}; height: 196px">{{{{ ing }}}}</textarea>
    </label>
    <label style="display: flex; flex-direction: column; gap: 6px">
      <span style="{SC}">Steps</span>
      <span style="font-size: 15px; font-style: italic; color: #6B5137">One step per line. Times like “bake 40 minutes” become timers.</span>
      <textarea onChange="{{{{ onSteps }}}}" placeholder="Mix the flour and eggs.&#10;Bake at 180 °C for 40 minutes." style="{LINED}; height: 196px">{{{{ steps }}}}</textarea>
    </label>
    <sc-if value="{{{{ err }}}}" hint-placeholder-val="{{{{ false }}}}"><p style="margin: 0; font-size: 16px; color: #8E2F23">{{{{ err }}}}</p></sc-if>
  </div>
  <div style="padding: 10px 26px 26px; position: relative; z-index: 6">
    <button type="button" onClick="{{{{ save }}}}" style="{BTN}; width: 100%">Save to my book</button>
  </div>
''' + overlay(10) + tail(GO + r"""class Component extends DCLogic {
  constructor(props) { super(props); this.state = this.blank(); }
  blank() { return { title: '', cat: null, minutes: '', ing: '', steps: '', img: '', err: '', all: '', splitMsg: '' }; }
  onShow() { if (!this.state.title && !this.state.ing) this.state = this.blank(); }
  renderVals() {
    const st = this.state;
    return {
      title: st.title, onTitle: e => { this.state.title = e.target.value; },
      all: st.all, onAll: e => { this.state.all = e.target.value; }, splitMsg: st.splitMsg,
      split: () => {
        const t = (this.state.all || '').trim(); if (!t) return;
        const p = RB.splitRecipe(t);
        if (!p.ingredients.length) { this.setState({ splitMsg: '', err: 'I couldn’t find the ingredients in that text. You can type them in the boxes below.' }); return; }
        this.setState({ title: this.state.title || p.title || '', ing: p.ingredients.join('\n'), steps: p.steps.join('\n'), err: '',
          splitMsg: p.ingredients.length + ' ingredients and ' + p.steps.length + (p.steps.length === 1 ? ' step' : ' steps') + ' found. Change anything that’s wrong.' });
      },
      cats: [{ c: 'Let Tastique choose', v: null }].concat(RB.CATS.map(c => ({ c, v: c }))).map(o => {
        const on = st.cat === o.v;
        return { c: o.c, pressed: on ? 'true' : 'false', bg: on ? '#3A2716' : 'transparent', fg: on ? '#F6E8C8' : '#3A2716', pick: () => this.setState({ cat: o.v }) };
      }),
      minutes: st.minutes, onMinutes: e => { this.state.minutes = e.target.value; },
      ing: st.ing, onIng: e => { this.state.ing = e.target.value; },
      steps: st.steps, onSteps: e => { this.state.steps = e.target.value; },
      hasImg: !!st.img, img: st.img, imgLabel: st.img ? 'Change picture' : 'Add a picture',
      onFile: e => { const f = e.target.files && e.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => this.setState({ img: r.result }); r.readAsDataURL(f); },
      err: st.err,
      save: () => {
        if (!st.title.trim()) { this.setState({ err: 'Give your recipe a name in the Name box.' }); return; }
        if (!st.ing.trim()) { this.setState({ err: 'Add at least one ingredient.' }); return; }
        RB.importManual({ title: st.title.trim(), cat: st.cat, minutes: parseInt(st.minutes, 10) || null, ingredients: st.ing, steps: st.steps })
          .then(res => {
            this.state = this.blank();
            if (res.flags.length) go('Substitute'); else { RB.commit(); go('Recipe'); }
          }, e => this.setState({ err: e.message }));
      }
    };
  }
}""")

# the shared illustration component is the design's own
files['Dish.dc.html'] = open(HERE + 'design/Dish.dc.html').read()
for n, t in files.items():
    open(OUT + n, 'w').write(t)
print(sorted(files))
