package cat.mini4wd.app;

import android.Manifest;
import android.app.Activity;
import android.content.ClipData;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.provider.MediaStore;
import android.util.Base64;
import android.widget.Toast;
import android.os.Bundle;
import android.graphics.Insets;
import android.view.View;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;

public class MainActivity extends Activity {
    private static final int REQ_CAMERA = 1;
    private static final int REQ_FILE = 2;
    private WebView web;
    private PermissionRequest pendingPermission;
    private ValueCallback<Uri[]> fileCallback;

    private FrameLayout root;
    private int insetTop = 0, insetBottom = 0;

    private void pushInsets() {
        if (web == null || Build.VERSION.SDK_INT < 35) return;
        web.evaluateJavascript("document.documentElement.style.setProperty('--sat','" + insetTop
                + "px');document.documentElement.style.setProperty('--sab','" + insetBottom + "px')", null);
    }

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        if (Build.VERSION.SDK_INT < 35) getWindow().setStatusBarColor(0xFFB30F16);
        web = new WebView(this);
        // Android 13+ (y obligatorio con targetSdk 36 en Android 16): el botón/gesto Atrás llega por aquí, no por onBackPressed
        if (Build.VERSION.SDK_INT >= 33) {
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
                android.window.OnBackInvokedDispatcher.PRIORITY_DEFAULT, new android.window.OnBackInvokedCallback() {
                    @Override public void onBackInvoked() { handleBack(); }
                });
        }
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false); // file:///android_asset sigue funcionando
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        web.setWebViewClient(new WebViewClient() {
            @Override
            public void onPageFinished(WebView v, String url) {
                pushInsets();
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, String url) {
                if (url.startsWith("file:///android_asset/")) return false;
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
                } catch (Exception e) { /* sin app para abrirlo */ }
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(PermissionRequest request) {
                if (checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) {
                    request.grant(request.getResources());
                } else {
                    pendingPermission = request;
                    requestPermissions(new String[]{Manifest.permission.CAMERA}, REQ_CAMERA);
                }
            }

            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                try {
                    startActivityForResult(params.createIntent(), REQ_FILE);
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
                return true;
            }
        });
        web.addJavascriptInterface(new Bridge(), "Native");
        // Android 15+ dibuja de borde a borde: la web recibe los márgenes de las barras como variables CSS
        // (--sat / --sab) y el teclado encoge el contenedor para no tapar los campos.
        root = new FrameLayout(this);
        root.addView(web, new FrameLayout.LayoutParams(-1, -1));
        if (Build.VERSION.SDK_INT >= 35) {
            root.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
                @Override
                public WindowInsets onApplyWindowInsets(View v, WindowInsets in) {
                    Insets bars = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
                    Insets ime = in.getInsets(WindowInsets.Type.ime());
                    float d = getResources().getDisplayMetrics().density;
                    boolean kb = ime.bottom > bars.bottom;
                    v.setPadding(0, 0, 0, kb ? ime.bottom : 0);
                    insetTop = Math.round(bars.top / d);
                    insetBottom = kb ? 0 : Math.round(bars.bottom / d);
                    pushInsets();
                    return WindowInsets.CONSUMED;
                }
            });
        }
        setContentView(root);
        if (state != null) web.restoreState(state);
        else web.loadUrl("file:///android_asset/index.html");
    }

    /** Descarga una página sin las restricciones CORS del WebView (solo GET de texto). */
    private class Bridge {
        @JavascriptInterface
        public void fetch(final String url, final String id) {
            new Thread(new Runnable() {
                @Override
                public void run() {
                    boolean ok = false;
                    String text;
                    try {
                        if (!url.startsWith("https://")) throw new Exception("solo https");
                        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
                        c.setConnectTimeout(10000);
                        c.setReadTimeout(15000);
                        c.setRequestProperty("User-Agent", "CatalunyaMini4WD/0.6");
                        BufferedReader r = new BufferedReader(new InputStreamReader(c.getInputStream(), "UTF-8"));
                        StringBuilder sb = new StringBuilder();
                        char[] buf = new char[8192];
                        int n;
                        while ((n = r.read(buf)) > 0 && sb.length() < 3000000) sb.append(buf, 0, n);
                        r.close();
                        text = sb.toString();
                        ok = c.getResponseCode() < 400;
                    } catch (Exception e) {
                        text = String.valueOf(e.getMessage());
                    }
                    final String js = "window.__nfDone(" + org.json.JSONObject.quote(id) + "," + ok + "," + org.json.JSONObject.quote(text) + ")";
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            web.evaluateJavascript(js, null);
                        }
                    });
                }
            }).start();
        }
        /** Abre el menú de compartir de Android con un archivo (imagen de pista o copia de seguridad, en base64). */
        @JavascriptInterface
        public void shareFile(final String b64, final String name, final String mime) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    try {
                        File dir = new File(getCacheDir(), "share");
                        dir.mkdirs();
                        File[] old = dir.listFiles();
                        if (old != null) for (File o : old) o.delete();
                        File f = new File(dir, safeName(name, mime));
                        FileOutputStream out = new FileOutputStream(f);
                        out.write(Base64.decode(b64, Base64.DEFAULT));
                        out.close();
                        Uri uri = Uri.parse("content://" + ImageProvider.AUTH + "/" + Uri.encode(f.getName()));
                        Intent send = new Intent(Intent.ACTION_SEND);
                        send.setType(mime);
                        send.putExtra(Intent.EXTRA_STREAM, uri);
                        send.setClipData(ClipData.newRawUri("", uri));
                        send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                        startActivity(Intent.createChooser(send, null));
                    } catch (Exception e) {
                        Toast.makeText(MainActivity.this, String.valueOf(e.getMessage()), Toast.LENGTH_LONG).show();
                    }
                }
            });
        }

        /** Guardar en la galería solo en Android 10+ (sin pedir permisos de almacenamiento). */
        @JavascriptInterface
        public boolean canSaveImage() {
            return Build.VERSION.SDK_INT >= 29;
        }

        @JavascriptInterface
        public void saveImage(final String b64, final String name) {
            if (Build.VERSION.SDK_INT < 29) return;
            try {
                ContentValues v = new ContentValues();
                v.put(MediaStore.MediaColumns.DISPLAY_NAME, safeName(name, "image/png"));
                v.put(MediaStore.MediaColumns.MIME_TYPE, "image/png");
                v.put("relative_path", "Pictures/Catalunya Mini 4WD");
                Uri uri = getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, v);
                if (uri == null) throw new Exception("MediaStore");
                OutputStream out = getContentResolver().openOutputStream(uri);
                out.write(Base64.decode(b64, Base64.DEFAULT));
                out.close();
            } catch (final Exception e) {
                runOnUiThread(new Runnable() {
                    @Override
                    public void run() {
                        Toast.makeText(MainActivity.this, String.valueOf(e.getMessage()), Toast.LENGTH_LONG).show();
                    }
                });
            }
        }
    }

    private static String safeName(String n, String mime) {
        String ext = "application/json".equals(mime) ? ".json" : ".png";
        String s = (n == null ? "archivo" + ext : n).replaceAll("[^A-Za-z0-9_.-]", "_");
        if (!s.endsWith(ext)) s += ext;
        return s;
    }


    @Override
    public void onRequestPermissionsResult(int code, String[] perms, int[] results) {
        if (code == REQ_CAMERA && pendingPermission != null) {
            if (results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED) {
                pendingPermission.grant(pendingPermission.getResources());
            } else {
                pendingPermission.deny();
            }
            pendingPermission = null;
        }
    }

    @Override
    protected void onActivityResult(int code, int result, Intent data) {
        if (code == REQ_FILE && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(result, data));
            fileCallback = null;
            return;
        }
        super.onActivityResult(code, result, data);
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    public void onBackPressed() { handleBack(); }

    // Atrás: cierra la ventana abierta o vuelve a Inicio; en Inicio, manda la app al fondo
    private void handleBack() {
        web.evaluateJavascript("(window.appBack&&window.appBack())?'1':'0'", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String v) {
                if (v == null || !v.contains("1")) moveTaskToBack(true);
            }
        });
    }
}
