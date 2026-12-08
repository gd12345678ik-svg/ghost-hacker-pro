
[app]

title = GHOST HACKER PRO
package.name = ghosthackerpro
package.domain = org.ghost

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy,liblzma

orientation = portrait
fullscreen = 0

android.permissions = CAMERA

android.api = 35
android.minapi = 23
android.ndk = 27c
android.build_tools_version = 35.0.0
android.archs = arm64-v8a
android.skip_update = True

p4a.branch = v2024.01.21

[buildozer]

log_level = 2
warn_on_root = 1
