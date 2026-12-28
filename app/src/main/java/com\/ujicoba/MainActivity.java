package com.ujicoba;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.Bundle;
import android.provider.Settings;
import android.util.Log;

import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;

import java.util.ArrayList;
import java.util.List;

public class MainActivity extends Activity {

    private static final String TAG = "MainActivity";
    private static final int REQ_PERMISSIONS = 1001;
    private static final int REQ_MEDIA_PROJECTION = 1002;

    private String deviceId;
    private ScreenCapturer capturer;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        deviceId = Settings.Secure.getString(
            getContentResolver(), Settings.Secure.ANDROID_ID);
        if (deviceId == null) deviceId = "unknown";

        List<String> missing = collectMissingPermissions();
        if (!missing.isEmpty()) {
            ActivityCompat.requestPermissions(
                this, missing.toArray(new String[0]), REQ_PERMISSIONS);
        } else {
            requestMediaProjection();
        }
    }

    private List<String> collectMissingPermissions() {
        List<String> perms = new ArrayList<>();
        perms.add(Manifest.permission.FOREGROUND_SERVICE);

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            perms.add(Manifest.permission.POST_NOTIFICATIONS);
            perms.add(Manifest.permission.READ_MEDIA_IMAGES);
            perms.add(Manifest.permission.READ_MEDIA_VIDEO);
        } else if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            perms.add(Manifest.permission.READ_EXTERNAL_STORAGE);
        } else {
            perms.add(Manifest.permission.WRITE_EXTERNAL_STORAGE);
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            perms.add(Manifest.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION);
        }

        List<String> missing = new ArrayList<>();
        for (String p : perms) {
            if (ContextCompat.checkSelfPermission(this, p)
                    != PackageManager.PERMISSION_GRANTED) {
                missing.add(p);
            }
        }
        return missing;
    }

    @Override
    public void onRequestPermissionsResult(int requestCode,
                                           String[] permissions,
                                           int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQ_PERMISSIONS) {
            requestMediaProjection();
        }
    }

    private void requestMediaProjection() {
        Intent intent = ScreenCapturer.createIntent(this);
        startActivityForResult(intent, REQ_MEDIA_PROJECTION);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);

        if (requestCode == REQ_MEDIA_PROJECTION) {
            if (resultCode == RESULT_OK && data != null) {
                Log.i(TAG, "MediaProjection granted");
                startForegroundService();
                capturer = new ScreenCapturer(this);
                capturer.start(resultCode, data, deviceId);
            } else {
                Log.w(TAG, "MediaProjection denied");
                startForegroundService();
            }
            finish();
        }
    }

    private void startForegroundService() {
        Intent svc = new Intent(this, C2Service.class);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            startForegroundService(svc);
        } else {
            startService(svc);
        }
    }
}
