package com.example.ihatemylife.viewmodel

import android.app.Application
import android.content.SharedPreferences
import androidx.lifecycle.AndroidViewModel
import com.example.ihatemylife.api.ApiConfig
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

/**
 * ViewModel for SettingsActivity
 * Manages theme and backend base URL (для подключения к Railway или локальному серверу).
 */
class SettingsViewModel(application: Application) : AndroidViewModel(application) {
    private val app = application
    private val prefs: SharedPreferences = application.getSharedPreferences("app_settings", 0)

    private val _isDarkTheme = MutableStateFlow(prefs.getBoolean("dark_theme", true))
    val isDarkTheme: StateFlow<Boolean> = _isDarkTheme.asStateFlow()

    fun getBaseUrl(): String = ApiConfig.getBaseUrl(app)

    fun setBaseUrl(url: String) {
        ApiConfig.setBaseUrl(app, url.trim())
        com.example.ihatemylife.api.ApiClient.reset()
    }

    fun setDarkTheme(enabled: Boolean) {
        _isDarkTheme.value = enabled
        prefs.edit().putBoolean("dark_theme", enabled).apply()
    }
}
