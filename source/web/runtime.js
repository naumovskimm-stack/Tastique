(function () {
  var SRC = window.__SRC__;
  var root = document.getElementById('app');
  var compiled = {}, instances = {}, styled = {}, current = null, lastShown = null, pending = false;
  var RE = /\{\{\s*([^}]+?)\s*\}\}/g;

  function DCLogic(props) { this.props = props || {}; this.state = {}; }
  DCLogic.prototype.setState = function (p) {
    if (typeof p === 'function') p = p(this.state);
    this.state = Object.assign({}, this.state, p);
    schedule();
  };
  DCLogic.prototype.forceUpdate = function () { schedule(); };
  window.DCLogic = DCLogic;

  function addStyle(css) { if (styled[css]) return; styled[css] = 1; var s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); }
  function addLink(href) { if (styled[href]) return; styled[href] = 1; var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = href; document.head.appendChild(l); }

  function compile(name) {
    if (compiled[name]) return compiled[name];
    var doc = new DOMParser().parseFromString(SRC[name], 'text/html');
    var xdc = doc.querySelector('x-dc');
    var helmet = xdc.querySelector('helmet');
    if (helmet) {
      helmet.querySelectorAll('style').forEach(function (s) { addStyle(s.textContent); });
      helmet.querySelectorAll('link').forEach(function (l) { addLink(l.getAttribute('href')); });
      helmet.remove();
    }
    var sc = doc.querySelector('script[data-dc-script]');
    var Cls = new Function('DCLogic', sc.textContent + '\nreturn Component;')(DCLogic);
    var props = JSON.parse(sc.getAttribute('data-props') || '{}'), defaults = {};
    Object.keys(props).forEach(function (k) { if (k[0] !== '$' && props[k] && 'default' in props[k]) defaults[k] = props[k]['default']; });
    return (compiled[name] = { tpl: xdc, Cls: Cls, defaults: defaults });
  }

  function resolve(path, scope) {
    if (path == null) return undefined;
    path = path.trim();
    if (path === 'true') return true;
    if (path === 'false') return false;
    if (path === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(path)) return +path;
    if (/^(['"]).*\1$/.test(path)) return path.slice(1, -1);
    var v = scope, parts = path.split('.');
    for (var i = 0; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  function interp(str, scope) { return str.replace(RE, function (m, p) { var v = resolve(p, scope); return v == null ? '' : String(v); }); }
  function whole(str) { var m = str && str.match(/^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/); return m ? m[1] : null; }

  function renderNodes(nodes, scope, out) { for (var i = 0; i < nodes.length; i++) renderNode(nodes[i], scope, out); }
  function renderNode(n, scope, out) {
    if (n.nodeType === 3) { out.push(document.createTextNode(interp(n.nodeValue, scope))); return; }
    if (n.nodeType !== 1) return;
    var tag = n.localName;
    if (tag === 'sc-for') {
      var list = resolve(whole(n.getAttribute('list')), scope) || [], as = n.getAttribute('as') || 'item';
      list.forEach(function (it, i) { var s = Object.create(scope); s[as] = it; s.$index = i; renderNodes(n.childNodes, s, out); });
      return;
    }
    if (tag === 'sc-if') { if (resolve(whole(n.getAttribute('value')), scope)) renderNodes(n.childNodes, scope, out); return; }
    if (tag === 'dc-import') {
      var c = compile(n.getAttribute('name') + '.dc.html'), props = {};
      Array.prototype.forEach.call(n.attributes, function (a) {
        if (a.name === 'name' || a.name.indexOf('hint-') === 0) return;
        var w = whole(a.value), key = a.name.replace(/-([a-z])/g, function (m, ch) { return ch.toUpperCase(); });
        props[key] = w != null ? resolve(w, scope) : a.value;
      });
      var inst = new c.Cls(Object.assign({}, c.defaults, props));
      var wrap = document.createElement('div'); wrap.style.cssText = 'width:100%;height:100%';
      var kids = []; renderNodes(c.tpl.childNodes, inst.renderVals(), kids);
      kids.forEach(function (k) { wrap.appendChild(k); });
      out.push(wrap); return;
    }
    var el = n.cloneNode(false);
    Array.prototype.slice.call(n.attributes).forEach(function (a) {
      var name = a.name, w = whole(a.value);
      if (name.indexOf('hint-') === 0) { el.removeAttribute(name); return; }
      if (name.indexOf('on') === 0) {
        el.removeAttribute(name);
        var fn = w != null ? resolve(w, scope) : null;
        if (typeof fn === 'function') {
          var ev = name.slice(2);
          if (ev === 'change') ev = (el.type === 'checkbox' || el.type === 'radio' || tag === 'select') ? 'change' : 'input';
          el.addEventListener(ev, fn);
        }
        return;
      }
      if (name === 'checked') { el.removeAttribute('checked'); el.checked = !!(w != null ? resolve(w, scope) : true); return; }
      if (name === 'value' && (tag === 'input' || tag === 'textarea')) {
        var v0 = w != null ? resolve(w, scope) : a.value; v0 = v0 == null ? '' : String(v0);
        el.setAttribute('value', v0); el.value = v0; return;
      }
      if (a.value.indexOf('{{') >= 0) {
        var v = w != null ? resolve(w, scope) : interp(a.value, scope);
        if (v === false || v == null) el.removeAttribute(name); else el.setAttribute(name, String(v));
      }
    });
    if (tag === 'a') {
      var href = el.getAttribute('href') || '';
      if (/\.dc\.html$/.test(href)) {
        var target = href.replace(/^\.?\//, '');
        el.setAttribute('href', '#' + target.replace('.dc.html', ''));
      } else if (/^https?:/.test(href)) { el.setAttribute('target', '_blank'); }
    }
    var kids2 = []; renderNodes(n.childNodes, scope, kids2);
    kids2.forEach(function (k) { el.appendChild(k); });
    out.push(el);
  }

  function saveState() {
    var all = root.getElementsByTagName('*'), s = { scroll: [], focus: null };
    for (var i = 0; i < all.length; i++) {
      var e = all[i];
      if (e.scrollTop || e.scrollLeft) s.scroll.push([i, e.scrollTop, e.scrollLeft]);
      if (e === document.activeElement) { var st = null, en = null; try { st = e.selectionStart; en = e.selectionEnd; } catch (x) {} s.focus = [i, st, en]; }
    }
    return s;
  }
  function restoreState(s) {
    var all = root.getElementsByTagName('*');
    s.scroll.forEach(function (r) { var e = all[r[0]]; if (e) { e.scrollTop = r[1]; e.scrollLeft = r[2]; } });
    if (s.focus) { var e = all[s.focus[0]]; if (e && e.focus) { e.focus(); try { if (s.focus[1] != null) e.setSelectionRange(s.focus[1], s.focus[2]); } catch (x) {} } }
  }

  function show() {
    var name = current, c = compile(name), inst = instances[name];
    if (!inst) inst = instances[name] = new c.Cls(Object.assign({}, c.defaults));
    if (lastShown !== name && inst.onShow) inst.onShow();
    var out = []; renderNodes(c.tpl.childNodes, inst.renderVals(), out);
    var same = lastShown === name, saved = same ? saveState() : null;
    root.replaceChildren.apply(root, out);
    if (saved) restoreState(saved);
    lastShown = name;
    if (!inst._mounted) { inst._mounted = true; if (inst.componentDidMount) inst.componentDidMount(); }
  }
  window.__rerender = function () { schedule(); };
  function schedule() { if (pending) return; pending = true; requestAnimationFrame(function () { pending = false; show(); }); }
  function route() {
    var h = decodeURIComponent(location.hash.slice(1)) || 'Main';
    var name = h + '.dc.html';
    current = SRC[name] ? name : 'Main.dc.html';
    try { if (window.Tastique) window.Tastique.keepScreenOn(current === 'Cook.dc.html'); } catch (e) {}
    show();
  }
  window.__go = function (name) {
    if (current === name + '.dc.html') { lastShown = null; show(); } else location.hash = name;
  };
  window.addEventListener('hashchange', route);
  route();
})();
