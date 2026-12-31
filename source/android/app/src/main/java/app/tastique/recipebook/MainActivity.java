package app.tastique.recipebook;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.graphics.Typeface;
import android.media.MediaMetadataRetriever;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.util.Base64;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.HashMap;
import java.util.Iterator;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * Tastique: the recipe book runs as a page inside a WebView. This activity gives
 * the page what a page can't do alone: fetch other sites with the user's own
 * logins, read a post in a hidden browser, open a log-in window, pick photos,
 * keep the screen on while cooking, and share text.
 */
public class MainActivity extends Activity {

    private static final String PAGE = "file:///android_asset/index.html";
    private static final int PICK_FILE = 7;
    private static final String UA_FALLBACK =
            "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36";

    private final Handler ui = new Handler(Looper.getMainLooper());
    private final ExecutorService pool = Executors.newFixedThreadPool(3);

    private FrameLayout root;
    private WebView web;
    private View loginPanel;
    private String loginService;
    private WebView reader;
    private ValueCallback<Uri[]> fileCallback;
    private String sharedImage;
    private String userAgent = UA_FALLBACK;
    private WebView ocrView;
    private boolean ocrReady;
    private final List<String> ocrQueue = new ArrayList<>();
    private static final String ASSET_HOST = "appassets.androidplatform.net";

    private void applyBars(boolean dark) {
        Window w = getWindow();
        w.setStatusBarColor(dark ? 0xFF241A12 : 0xFFF1E6CC);
        w.setNavigationBarColor(dark ? 0xFF16100B : 0xFF4A3220);
        w.getDecorView().setSystemUiVisibility(dark ? 0 : View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
        if (web != null) web.setBackgroundColor(dark ? 0xFF241A12 : 0xFFF1E6CC);
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        Window window = getWindow();
        applyBars(getSharedPreferences("tastique", MODE_PRIVATE).getBoolean("dark", false));

        root = new FrameLayout(this);
        web = newWebView();
        WebSettings s = web.getSettings();
        s.setAllowFileAccess(true);
        s.setAllowUniversalAccessFromFileURLs(true);
        userAgent = s.getUserAgentString().replace("; wv", "");
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                try {
                    Intent pick = new Intent(Intent.ACTION_GET_CONTENT);
                    pick.addCategory(Intent.CATEGORY_OPENABLE);
                    pick.setType("image/*");
                    startActivityForResult(Intent.createChooser(pick, "Choose a photo"), PICK_FILE);
                    return true;
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
            }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri url = request.getUrl();
                if ("file".equals(url.getScheme())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, url)); } catch (Exception ignored) { }
                return true;
            }
        });
        web.addJavascriptInterface(new Bridge(), "Tastique");
        root.addView(web, new FrameLayout.LayoutParams(-1, -1));
        setContentView(root);

        CookieManager.getInstance().setAcceptCookie(true);
        handleIntent(getIntent(), true);
    }

    private WebView newWebView() {
        WebView w = new WebView(this);
        WebSettings s = w.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setUserAgentString(s.getUserAgentString().replace("; wv", ""));
        CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
        return w;
    }

    // ------------------------------------------------------------------ shared links and photos
    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        handleIntent(intent, false);
    }

    private void handleIntent(Intent intent, boolean first) {
        String hash = "";
        String shared = null;
        if (intent != null && Intent.ACTION_SEND.equals(intent.getAction())) {
            String type = intent.getType() == null ? "" : intent.getType();
            if (type.startsWith("image/")) {
                Uri uri = intent.getParcelableExtra(Intent.EXTRA_STREAM);
                sharedImage = uri == null ? null : imageAsDataUrl(uri);
                hash = "#Photo";
            } else {
                shared = intent.getStringExtra(Intent.EXTRA_TEXT);
                hash = "#Share";
            }
        }
        if (first) {
            web.loadUrl(PAGE + (shared != null ? "?shared=" + Uri.encode(shared) : "") + hash);
        } else if (shared != null) {
            js("window.__onShared && window.__onShared(" + JSONObject.quote(shared) + ")");
        } else if (hash.length() > 0) {
            js("window.__onSharedImage && window.__onSharedImage()");
        }
    }

    private String imageAsDataUrl(Uri uri) {
        try (InputStream in = getContentResolver().openInputStream(uri)) {
            Bitmap bmp = BitmapFactory.decodeStream(in);
            if (bmp == null) return null;
            int max = 1800, w = bmp.getWidth(), h = bmp.getHeight();
            if (Math.max(w, h) > max) {
                float k = max / (float) Math.max(w, h);
                bmp = Bitmap.createScaledBitmap(bmp, Math.round(w * k), Math.round(h * k), true);
            }
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            bmp.compress(Bitmap.CompressFormat.JPEG, 88, out);
            return "data:image/jpeg;base64," + Base64.encodeToString(out.toByteArray(), Base64.NO_WRAP);
        } catch (Exception e) {
            return null;
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == PICK_FILE && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
            fileCallback = null;
        }
    }

    @Override
    public void onBackPressed() {
        if (loginPanel != null) { closeLogin(); return; }
        // on the recipe book itself, Back leaves the app instead of walking through old pages
        web.evaluateJavascript("location.hash", v -> {
            String h = v == null ? "" : v.replace("\"", "");
            if ((h.isEmpty() || h.equals("#") || h.equals("#Main") || h.equals("null")) || !web.canGoBack()) MainActivity.super.onBackPressed();
            else web.goBack();
        });
    }

    private void js(final String code) {
        ui.post(() -> web.evaluateJavascript(code, null));
    }

    // ------------------------------------------------------------------ log-in window
    private void openLogin(String service, String url) {
        closeLogin();
        loginService = service;
        LinearLayout panel = new LinearLayout(this);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setBackgroundColor(0xFFF1E6CC);

        LinearLayout bar = new LinearLayout(this);
        bar.setOrientation(LinearLayout.HORIZONTAL);
        bar.setGravity(Gravity.CENTER_VERTICAL);
        int pad = dp(12);
        bar.setPadding(pad, dp(8), pad, dp(8));
        bar.setBackgroundColor(0xFF4A3220);
        TextView title = new TextView(this);
        title.setText("Log in to " + service + ", then tap Done");
        title.setTextColor(0xFFF6E2B0);
        title.setTextSize(TypedValue.COMPLEX_UNIT_SP, 16);
        title.setTypeface(Typeface.SERIF);
        bar.addView(title, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f));
        Button done = new Button(this);
        done.setText("Done");
        done.setAllCaps(false);
        done.setTextColor(Color.WHITE);
        done.setBackgroundColor(0xFF8E2F23);
        done.setOnClickListener(v -> closeLogin());
        bar.addView(done, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, dp(44)));
        panel.addView(bar, new LinearLayout.LayoutParams(-1, ViewGroup.LayoutParams.WRAP_CONTENT));

        WebView w = newWebView();
        w.setWebViewClient(new WebViewClient());
        panel.addView(w, new LinearLayout.LayoutParams(-1, 0, 1f));
        w.loadUrl(url);

        root.addView(panel, new FrameLayout.LayoutParams(-1, -1));
        loginPanel = panel;
    }

    private void closeLogin() {
        if (loginPanel == null) return;
        CookieManager.getInstance().flush();
        root.removeView(loginPanel);
        loginPanel = null;
        String svc = loginService;
        loginService = null;
        js("window.__loginClosed && window.__loginClosed(" + JSONObject.quote(svc == null ? "" : svc) + ")");
    }

    // ------------------------------------------------------------------ photo reading
    // Text recognition runs in its own hidden page served from a secure in-app address,
    // because the phone's browser won't let a file:// page load the reader's language files.
    private WebResourceResponse serveAsset(Uri u) {
        if (u == null || !ASSET_HOST.equals(u.getHost())) return null;
        String path = u.getPath() == null ? "" : u.getPath().replaceFirst("^/", "");
        String mime = path.endsWith(".html") ? "text/html" : path.endsWith(".js") ? "application/javascript"
                : path.endsWith(".wasm") ? "application/wasm" : path.endsWith(".gz") ? "application/gzip" : "application/octet-stream";
        try {
            WebResourceResponse r = new WebResourceResponse(mime, path.endsWith(".html") || path.endsWith(".js") ? "UTF-8" : null, getAssets().open(path));
            Map<String, String> h = new HashMap<>();
            h.put("Access-Control-Allow-Origin", "*");
            r.setResponseHeaders(h);
            return r;
        } catch (Exception e) {
            return new WebResourceResponse("text/plain", "UTF-8", 404, "Not Found", null, null);
        }
    }

    private void ocr(String job) {
        if (ocrView == null) {
            ocrReady = false;
            ocrView = newWebView();
            ocrView.setVisibility(View.INVISIBLE);
            ocrView.addJavascriptInterface(new OcrBridge(), "TastiqueOcr");
            ocrView.setWebViewClient(new WebViewClient() {
                @Override
                public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                    return serveAsset(request.getUrl());
                }
                @Override
                public void onPageFinished(WebView view, String url) {
                    ocrReady = true;
                    for (String j : ocrQueue) view.evaluateJavascript(j, null);
                    ocrQueue.clear();
                }
            });
            root.addView(ocrView, 0, new FrameLayout.LayoutParams(dp(10), dp(10)));
            ocrView.loadUrl("https://" + ASSET_HOST + "/ocr/ocr.html");
        }
        if (ocrReady) ocrView.evaluateJavascript(job, null); else ocrQueue.add(job);
    }

    private class OcrBridge {
        @JavascriptInterface
        public void progress(String id, int pct) {
            js("window.__ocrProgress && window.__ocrProgress(" + JSONObject.quote(id) + "," + pct + ")");
        }
        @JavascriptInterface
        public void done(String id, String text) {
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + ",200," + JSONObject.quote(text == null ? "" : text) + ")");
        }
        @JavascriptInterface
        public void fail(String id, String msg) {
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + ",0," + JSONObject.quote(msg == null ? "" : msg) + ")");
        }
    }

    // ------------------------------------------------------------------ hidden reader
    private static final String EXTRACT =
            "(function(){var n=0,id=%s;function grab(){var d=document,m=function(p){var e=d.querySelector('meta[property=\"'+p+'\"],meta[name=\"'+p+'\"]');return e?e.getAttribute('content')||'':''};"
            + "var seen={},blocks=[];d.querySelectorAll('h1,h2,span,div[dir=auto],p,li,article').forEach(function(e){var t=(e.innerText||'').trim();if(t.length>=40&&t.length<9000&&!seen[t]){seen[t]=1;blocks.push(t)}});"
            + "blocks.sort(function(a,b){return b.length-a.length});var ld=[];d.querySelectorAll('script[type=\"application/ld+json\"]').forEach(function(s){ld.push(s.textContent)});"
            + "var vd=d.querySelector('video'),vs=vd?(vd.currentSrc||vd.src||''):'';if(!/^https?:/.test(vs))vs=m('og:video')||m('og:video:url')||m('og:video:secure_url')||'';return{title:d.title,ogTitle:m('og:title'),ogDesc:m('og:description'),desc:m('description'),image:m('og:image'),video:vs,site:m('og:site_name'),ld:ld,blocks:blocks.slice(0,15),url:location.href}}"
            + "function tick(){n++;var g=grab();var good=g.blocks.some(function(b){return b.split('\\n').length>=4});if(good||n>=14){TastiqueReader.done(id,JSON.stringify(g))}else setTimeout(tick,700)}setTimeout(tick,900)})()";

    private void readPage(final String id, String url) {
        stopReader();
        final WebView w = newWebView();
        w.setVisibility(View.INVISIBLE);
        w.addJavascriptInterface(new ReaderBridge(), "TastiqueReader");
        w.setWebViewClient(new WebViewClient() {
            boolean injected = false;
            @Override
            public void onPageFinished(WebView view, String u) {
                if (injected) return;
                injected = true;
                view.evaluateJavascript(String.format(EXTRACT, JSONObject.quote(id)), null);
            }
        });
        root.addView(w, 0, new FrameLayout.LayoutParams(-1, -1));
        reader = w;
        w.loadUrl(url);
        ui.postDelayed(() -> {
            if (reader == w) {
                stopReader();
                js("window.__readerDone && window.__readerDone(" + JSONObject.quote(id) + ",null)");
            }
        }, 25000);
    }

    private void stopReader() {
        if (reader == null) return;
        WebView w = reader;
        reader = null;
        root.removeView(w);
        w.destroy();
    }

    private class ReaderBridge {
        @JavascriptInterface
        public void done(final String id, final String json) {
            ui.post(() -> {
                stopReader();
                web.evaluateJavascript("window.__readerDone && window.__readerDone(" + JSONObject.quote(id) + "," + JSONObject.quote(json) + ")", null);
            });
        }
    }

    // ------------------------------------------------------------------ the page's bridge
    private class Bridge {
        /** Fetch a URL with the user's cookies. headers is a JSON object; "_binary":"1" returns base64. */
        @JavascriptInterface
        public void fetch(final String id, final String url, final String headers) {
            pool.execute(() -> {
                int status = 0;
                String body = "";
                try {
                    JSONObject h = new JSONObject(headers == null || headers.isEmpty() ? "{}" : headers);
                    boolean binary = "1".equals(h.optString("_binary"));
                    HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
                    c.setInstanceFollowRedirects(true);
                    c.setConnectTimeout(15000);
                    c.setReadTimeout(20000);
                    c.setRequestProperty("User-Agent", userAgent);
                    c.setRequestProperty("Accept-Language", "en-US,en;q=0.9,mk;q=0.8");
                    String cookie = CookieManager.getInstance().getCookie(url);
                    if (cookie != null) c.setRequestProperty("Cookie", cookie);
                    Iterator<String> keys = h.keys();
                    while (keys.hasNext()) {
                        String k = keys.next();
                        if (!k.startsWith("_")) c.setRequestProperty(k, h.getString(k));
                    }
                    status = c.getResponseCode();
                    InputStream in = status >= 400 ? c.getErrorStream() : c.getInputStream();
                    ByteArrayOutputStream out = new ByteArrayOutputStream();
                    if (in != null) {
                        byte[] buf = new byte[16384];
                        int n, total = 0;
                        while ((n = in.read(buf)) > 0 && total < 6_000_000) { out.write(buf, 0, n); total += n; }
                        in.close();
                    }
                    body = binary ? Base64.encodeToString(out.toByteArray(), Base64.NO_WRAP) : out.toString("UTF-8");
                } catch (Exception e) {
                    status = 0;
                    body = String.valueOf(e.getMessage());
                }
                js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + "," + status + "," + JSONObject.quote(body) + ")");
            });
        }

        /** Open a page in a hidden browser that uses the user's logins, and send back its text. */
        @JavascriptInterface
        public void readPage(final String id, final String url) {
            ui.post(() -> MainActivity.this.readPage(id, url));
        }

        @JavascriptInterface
        public void openLogin(final String service, final String url) {
            ui.post(() -> MainActivity.this.openLogin(service, url));
        }

        @JavascriptInterface
        public String cookies(String url) {
            String c = CookieManager.getInstance().getCookie(url);
            return c == null ? "" : c;
        }

        /** Sign out of a site by expiring its cookies. */
        @JavascriptInterface
        public void logout(String url, String domain) {
            CookieManager cm = CookieManager.getInstance();
            String c = cm.getCookie(url);
            if (c != null) {
                for (String part : c.split(";")) {
                    String name = part.split("=")[0].trim();
                    cm.setCookie(url, name + "=; Max-Age=0; Path=/; Domain=" + domain);
                    cm.setCookie(url, name + "=; Max-Age=0; Path=/");
                }
            }
            cm.flush();
        }

        @JavascriptInterface
        public void setDark(final boolean dark) {
            getSharedPreferences("tastique", MODE_PRIVATE).edit().putBoolean("dark", dark).apply();
            ui.post(() -> applyBars(dark));
        }

        @JavascriptInterface
        public boolean systemDark() {
            return (getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK) == android.content.res.Configuration.UI_MODE_NIGHT_YES;
        }

        @JavascriptInterface
        public void keepScreenOn(final boolean on) {
            ui.post(() -> {
                if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            });
        }

        @JavascriptInterface
        public void shareText(final String text) {
            ui.post(() -> {
                Intent send = new Intent(Intent.ACTION_SEND);
                send.setType("text/plain");
                send.putExtra(Intent.EXTRA_TEXT, text);
                startActivity(Intent.createChooser(send, "Share"));
            });
        }

        @JavascriptInterface
        public String takeSharedImage() {
            String s = sharedImage;
            sharedImage = null;
            return s == null ? "" : s;
        }

        /** A frame near the end of a video, where the finished dish usually is, skipping dark frames. */
        @JavascriptInterface
        public void videoFrame(final String id, final String url) {
            pool.execute(() -> {
                String b64 = null;
                MediaMetadataRetriever r = new MediaMetadataRetriever();
                try {
                    Map<String, String> h = new HashMap<>();
                    h.put("User-Agent", userAgent);
                    String ck = CookieManager.getInstance().getCookie(url);
                    if (ck != null) h.put("Cookie", ck);
                    r.setDataSource(url, h);
                    String ds = r.extractMetadata(MediaMetadataRetriever.METADATA_KEY_DURATION);
                    long dur = ds == null ? 0 : Long.parseLong(ds) * 1000L;
                    long[] times = { dur - 400_000L, dur - 1_500_000L, (long) (dur * 0.85), (long) (dur * 0.7), (long) (dur * 0.5) };
                    Bitmap best = null;
                    for (long t : times) {
                        if (t <= 0) continue;
                        Bitmap b = r.getFrameAtTime(t, MediaMetadataRetriever.OPTION_CLOSEST_SYNC);
                        if (b == null) continue;
                        if (best == null) best = b;
                        if (brightness(b) > 45) { best = b; break; }
                    }
                    if (best != null) {
                        int max = 1100, w = best.getWidth(), hh = best.getHeight();
                        if (Math.max(w, hh) > max) {
                            float k = max / (float) Math.max(w, hh);
                            best = Bitmap.createScaledBitmap(best, Math.round(w * k), Math.round(hh * k), true);
                        }
                        ByteArrayOutputStream out = new ByteArrayOutputStream();
                        best.compress(Bitmap.CompressFormat.JPEG, 88, out);
                        b64 = Base64.encodeToString(out.toByteArray(), Base64.NO_WRAP);
                    }
                } catch (Exception ignored) {
                } finally {
                    try { r.release(); } catch (Exception ignored) { }
                }
                js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + "," + (b64 != null ? 200 : 0) + "," + JSONObject.quote(b64 == null ? "" : b64) + ")");
            });
        }

        /** Read the text in a photo (a data: URL). Answers through __nativeDone. */
        @JavascriptInterface
        public void ocr(final String id, final String dataUrl) {
            final String job = "window.runOcr(" + JSONObject.quote(id) + "," + JSONObject.quote(dataUrl) + ")";
            ui.post(() -> MainActivity.this.ocr(job));
        }

        @JavascriptInterface
        public String version() {
            try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return "?"; }
        }

        @JavascriptInterface
        public int versionCode() {
            try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionCode; } catch (Exception e) { return 0; }
        }

        /** Download a newer Tastique and open the phone's installer. Progress goes to __updateProgress, the end to __nativeDone. */
        @JavascriptInterface
        public void installUpdate(final String id, final String url) {
            pool.execute(() -> downloadUpdate(id, url));
        }
    }

    // ------------------------------------------------------------------ updates
    private File pendingApk;
    private String pendingId;

    private void downloadUpdate(String id, String url) {
        File dir = new File(getCacheDir(), "updates");
        dir.mkdirs();
        File apk = new File(dir, "Tastique.apk");
        HttpURLConnection c = null;
        try {
            String u = url;
            for (int hop = 0; hop < 5; hop++) {   // GitHub sends the file from another address
                c = (HttpURLConnection) new URL(u).openConnection();
                c.setInstanceFollowRedirects(false);
                c.setConnectTimeout(15000);
                c.setReadTimeout(30000);
                c.setRequestProperty("User-Agent", userAgent);
                int code = c.getResponseCode();
                if (code >= 300 && code < 400 && c.getHeaderField("Location") != null) { u = new URL(new URL(u), c.getHeaderField("Location")).toString(); c.disconnect(); continue; }
                if (code != 200) throw new Exception("HTTP " + code);
                break;
            }
            long total = c.getContentLengthLong(), got = 0;
            int last = -1;
            try (InputStream in = c.getInputStream(); java.io.FileOutputStream out = new java.io.FileOutputStream(apk)) {
                byte[] buf = new byte[65536];
                int n;
                while ((n = in.read(buf)) > 0) {
                    out.write(buf, 0, n);
                    got += n;
                    int pct = total > 0 ? (int) (got * 100 / total) : -1;
                    if (pct != last) { last = pct; js("window.__updateProgress && window.__updateProgress(" + JSONObject.quote(id) + "," + pct + ")"); }
                }
            }
            // only hand over a real, newer Tastique
            android.content.pm.PackageInfo info = getPackageManager().getPackageArchiveInfo(apk.getPath(), 0);
            int mine = getPackageManager().getPackageInfo(getPackageName(), 0).versionCode;
            if (info == null || !getPackageName().equals(info.packageName)) throw new Exception("The download isn't a Tastique app.");
            if (info.versionCode <= mine) throw new Exception("You already have this version.");
            ui.post(() -> { pendingApk = apk; pendingId = id; installPending(); });
        } catch (Exception e) {
            String m = e.getMessage() == null ? "Download failed." : e.getMessage();
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + ",0," + JSONObject.quote(m) + ")");
        } finally {
            if (c != null) c.disconnect();
        }
    }

    private void installPending() {
        if (pendingApk == null) return;
        if (android.os.Build.VERSION.SDK_INT >= 26 && !getPackageManager().canRequestPackageInstalls()) {
            // Android asks once whether Tastique may install updates; we carry on when you come back
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(pendingId) + ",202,\"permission\")");
            try { startActivity(new Intent(android.provider.Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + getPackageName()))); } catch (Exception ignored) { }
            return;
        }
        File apk = pendingApk;
        String id = pendingId;
        pendingApk = null;
        pendingId = null;
        try {
            Uri uri = androidx_free_provider_uri(apk);
            Intent i = new Intent(Intent.ACTION_VIEW);
            i.setDataAndType(uri, "application/vnd.android.package-archive");
            i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
            startActivity(i);
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + ",200,\"installing\")");
        } catch (Exception e) {
            js("window.__nativeDone && window.__nativeDone(" + JSONObject.quote(id) + ",0," + JSONObject.quote("The installer didn't open: " + e.getMessage()) + ")");
        }
    }

    private Uri androidx_free_provider_uri(File f) {
        return Uri.parse("content://" + getPackageName() + ".updates/" + Uri.encode(f.getName()));
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (pendingApk != null && (android.os.Build.VERSION.SDK_INT < 26 || getPackageManager().canRequestPackageInstalls())) installPending();
    }

    private static int brightness(Bitmap b) {
        long sum = 0;
        int n = 0;
        for (int y = 0; y < 12; y++) for (int x = 0; x < 12; x++) {
            int c = b.getPixel(b.getWidth() * (2 * x + 1) / 24, b.getHeight() * (2 * y + 1) / 24);
            sum += (Color.red(c) * 3 + Color.green(c) * 6 + Color.blue(c)) / 10;
            n++;
        }
        return (int) (sum / n);
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }
}
