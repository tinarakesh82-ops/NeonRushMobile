[app]
title = Neon Drop Rush 3D
package.name = neondroprush3d
package.domain = org.neonrush
source.dir = .
source.include_exts = py,png,jpg,wav,ogg,json,ttf
version = 1.0
requirements = python3,pygame==2.5.2
orientation = landscape
fullscreen = 1
android.permissions = INTERNET
android.api = 34
android.minapi = 21
android.ndk_api = 21
android.archs = arm64-v8a
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/25.2.9519653
android.skip_update = True
android.accept_sdk_license = True
p4a.branch = release-2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
