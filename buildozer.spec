[app]
title = Marz SMS
package.name = marzsms
package.domain = ir.marzbani
source.dir = .
source.include_exts = py,kv,txt,md,png,jpg,atlas,ttf
source.exclude_dirs = tests,.github,__pycache__,.buildozer,bin
version = 1.1.0
requirements = python3,kivy,pyjnius,arabic-reshaper,python-bidi==0.4.2,six
orientation = portrait
fullscreen = 0

# The app does not request SEND_SMS. It opens the device SMS composer
# for one selected contact, and the user must press Send manually.
android.api = 36
android.sdk_path = /usr/local/lib/android/sdk
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True

p4a.branch = develop
p4a.source_dir = .p4a

[buildozer]
log_level = 2
warn_on_root = 1
