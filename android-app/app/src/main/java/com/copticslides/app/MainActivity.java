package com.copticslides.app;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.net.ConnectivityManager;
import android.net.NetworkCapabilities;
import android.webkit.ServiceWorkerClient;
import android.webkit.ServiceWorkerController;
import android.webkit.ValueCallback;
import android.webkit.WebResourceResponse;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Button;

public class MainActivity extends Activity {
    private static final String HOME = "https://copticslides.netlify.app/";
    private WebView web;
    private ProgressBar progress;
    private FrameLayout fullScreenContainer;
    private View customView;
    private WebChromeClient.CustomViewCallback customCallback;
    private WebChromeClient chromeClient;
    private ValueCallback<Uri[]> fileCallback;
    private static final int PICK_FILE = 41;

    @Override public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(Color.rgb(0x15,0x08,0x16));
        getWindow().setNavigationBarColor(Color.BLACK);
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.BLACK);
        LinearLayout content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        FrameLayout.LayoutParams fill = new FrameLayout.LayoutParams(-1,-1);
        root.addView(content, fill);
        fullScreenContainer = new FrameLayout(this);
        root.addView(fullScreenContainer, fill);
        fullScreenContainer.setVisibility(View.GONE);

        // No toolbar of our own: the website has its own top bar (back, contents, search, settings), and it is
        // drawn under the phone's status bar in the website's colours. A thin progress line shows over it while loading.
        progress = new ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal);
        progress.setMax(100);
        web = new WebView(this);
        web.setBackgroundColor(Color.BLACK);
        WebSettings settings = web.getSettings();
        settings.setJavaScriptEnabled(true);
        // the website tells the app its bar colour, so the phone's status bar matches the page (light or dark icons too)
        web.addJavascriptInterface(new Object() {
            @android.webkit.JavascriptInterface public void setBarColor(String hex) {
                runOnUiThread(() -> { try { setBars(Color.parseColor(hex)); } catch (Exception ignored) {} });
            }
        }, "CopticApp");
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setMediaPlaybackRequiresUserGesture(true);
        // The whole website is bundled inside the app (assets/site, copied in by the APK build), so with no
        // connection every page, the Synaxarium, the readings and the library still open. When the phone is
        // online the live website is used, so content updates still arrive without a new APK.
        if (android.os.Build.VERSION.SDK_INT >= 24) {
            ServiceWorkerController.getInstance().setServiceWorkerClient(new ServiceWorkerClient() {
                @Override public WebResourceResponse shouldInterceptRequest(WebResourceRequest request) { return offlineAsset(request); }
            });
        }
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) { return offlineAsset(request); }
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri=request.getUrl();
                if ("https".equalsIgnoreCase(uri.getScheme()) && "copticslides.netlify.app".equalsIgnoreCase(uri.getHost())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW,uri)); } catch (Exception ignored) {}
                return true;
            }
        });
        chromeClient = new WebChromeClient() {
            @Override public void onProgressChanged(WebView view,int p) { progress.setProgress(p); progress.setVisibility(p==100?View.GONE:View.VISIBLE); }
            @Override public void onShowCustomView(View view, CustomViewCallback callback) {
                if(customView!=null){callback.onCustomViewHidden();return;}
                customView=view;customCallback=callback;
                fullScreenContainer.addView(view,new FrameLayout.LayoutParams(-1,-1));
                fullScreenContainer.setVisibility(View.VISIBLE);
                content.setVisibility(View.GONE);
            }
            @Override public void onHideCustomView() { closeFullscreen(content); }
            // lets the website's "Open your song PDF" button pick a file on the phone
            @Override public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                Intent intent;
                try { intent = params.createIntent(); } catch (Exception e) { intent = new Intent(Intent.ACTION_GET_CONTENT); intent.setType("*/*"); }
                intent.addCategory(Intent.CATEGORY_OPENABLE);
                try { startActivityForResult(intent, PICK_FILE); }
                catch (Exception e) { fileCallback = null; return false; }
                return true;
            }
        };
        web.setWebChromeClient(chromeClient);
        content.addView(web,new LinearLayout.LayoutParams(-1,0,1));
        root.addView(progress, new FrameLayout.LayoutParams(-1, 6, Gravity.TOP));
        setContentView(root);
        if(savedInstanceState!=null) web.restoreState(savedInstanceState);
        else web.loadUrl(HOME);
    }
    private static final Map<String,String> MIME = new HashMap<>();
    static {
        MIME.put("html","text/html"); MIME.put("js","text/javascript"); MIME.put("css","text/css"); MIME.put("json","application/json");
        MIME.put("webmanifest","application/manifest+json"); MIME.put("svg","image/svg+xml"); MIME.put("png","image/png"); MIME.put("jpg","image/jpeg");
        MIME.put("jpeg","image/jpeg"); MIME.put("webp","image/webp"); MIME.put("gif","image/gif"); MIME.put("woff2","font/woff2"); MIME.put("woff","font/woff");
        MIME.put("ttf","font/ttf"); MIME.put("pdf","application/pdf"); MIME.put("txt","text/plain");
    }
    private boolean online() {
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE);
            NetworkCapabilities nc = cm.getNetworkCapabilities(cm.getActiveNetwork());
            return nc != null && nc.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED);
        } catch (Exception e) { return true; }
    }
    // the bundled copy of a page or file of the website, when the phone is offline
    private WebResourceResponse offlineAsset(WebResourceRequest request) {
        Uri uri = request.getUrl();
        if (!"GET".equalsIgnoreCase(request.getMethod()) || !"copticslides.netlify.app".equalsIgnoreCase(uri.getHost()) || online()) return null;
        String path = uri.getPath() == null ? "/" : uri.getPath();
        if (path.endsWith("/")) path += "index.html";
        if (path.contains("..")) return null;
        String name = path.substring(path.lastIndexOf('/') + 1);
        if (!name.contains(".")) path += "/index.html";
        try {
            InputStream in = getAssets().open("site" + path);
            String ext = path.substring(path.lastIndexOf('.') + 1).toLowerCase();
            String mime = MIME.containsKey(ext) ? MIME.get(ext) : "application/octet-stream";
            String enc = mime.startsWith("text/") || mime.contains("json") || mime.contains("svg") ? "utf-8" : null;
            WebResourceResponse r = new WebResourceResponse(mime, enc, in);
            Map<String,String> h = new HashMap<>(); h.put("Access-Control-Allow-Origin", "*"); h.put("Cache-Control", "no-cache");
            r.setResponseHeaders(h);
            return r;
        } catch (Exception e) { return null; }
    }
    private void setBars(int c) {
        getWindow().setStatusBarColor(c);
        boolean light = (Color.red(c) * 299 + Color.green(c) * 587 + Color.blue(c) * 114) / 1000 > 150;
        View d = getWindow().getDecorView();
        if (android.os.Build.VERSION.SDK_INT >= 30 && d.getWindowInsetsController() != null) {
            int f = android.view.WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS;
            d.getWindowInsetsController().setSystemBarsAppearance(light ? f : 0, f);
        } else {
            int v = d.getSystemUiVisibility();
            d.setSystemUiVisibility(light ? v | View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR : v & ~View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
        }
    }
    private void closeFullscreen(LinearLayout content) {
        if(customView==null)return;
        fullScreenContainer.removeView(customView);
        fullScreenContainer.setVisibility(View.GONE);
        content.setVisibility(View.VISIBLE);
        customView=null;
        if(customCallback!=null)customCallback.onCustomViewHidden();
        customCallback=null;
    }
    @Override public void onBackPressed() {
        if(customView!=null){chromeClient.onHideCustomView();return;}
        if(web.canGoBack()){web.goBack();return;}
        super.onBackPressed();
    }
    @Override protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == PICK_FILE && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
            fileCallback = null;
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }
    @Override protected void onSaveInstanceState(Bundle out) { web.saveState(out);super.onSaveInstanceState(out); }
    @Override protected void onDestroy(){web.destroy();super.onDestroy();}
}
