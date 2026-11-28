"""NordOS filesystem integration for TypewriterOS."""

import plistlib
import shutil
from pathlib import Path


def apply_layout(app, service, bundle, version, copied, copy_tree, profile):
    native_apps = Path("/ApplicationSpace/NordOS/Applications")
    native_bundle = native_apps / "Nord Write.app"

    # Actual application payload.
    backend = app / native_bundle.relative_to("/")
    backend.parent.mkdir(parents=True, exist_ok=True)

    # Lightweight reference copied into each new user's home.
    reference = app / "etc/skel/Applications/Nord Write.app/Contents"
    copy_tree(bundle, reference)

    shutil.move(str(bundle.parent), str(backend))

    runtime = backend / "Contents/Runtime"
    shutil.move(str(app / "usr/lib/nord-write"), str(runtime))

    # Transitional compatibility paths.
    (app / "usr/lib/nord-write").symlink_to(
        "../../ApplicationSpace/NordOS/Applications/Nord Write.app/Contents/Runtime"
    )
    (app / "Applications/Nord Write.app").symlink_to(native_bundle)

    for contents in (reference, backend / "Contents"):
        manifest = contents / "Info.plist"
        data = plistlib.loads(manifest.read_bytes())
        data["TypewriterExecution"]["environment"] = "nordos"
        data["NordOSPayload"] = str(native_bundle)
        data["CFBundleShortVersionString"] = version
        data["CFBundleDisplayName"] = profile["product_name"]
        manifest.write_bytes(plistlib.dumps(data))

    launcher = backend / "Contents/MacOS/launch"
    launcher.write_text(
        launcher.read_text().replace(
            "/usr/lib/nord-write/editor",
            '"/ApplicationSpace/NordOS/Applications/Nord Write.app/Contents/Runtime/editor"'
        )
    )

    launcher = reference / "MacOS/launch"
    launcher.write_text('#!/bin/sh\nif [ "$#" -eq 1 ]; then\n    case "$1" in\n        /*) exec /usr/local/bin/nord-user-api launch nord-write --document "$1";;\n    esac\nfi\nexec /usr/local/bin/nord-user-api launch nord-write "$@"\n')
    launcher.chmod(0o755)

    desktop_launcher = app / "usr/bin/nord-write"
    desktop_launcher.unlink()
    copied(launcher, desktop_launcher)

    # Nord Cloud belongs to the native system services.
    cloud_payload = service / "ApplicationSpace/NordOS/System/Services/NordCloud"
    cloud_payload.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(service / "opt/nordos-cloud"), str(cloud_payload))
    (service / "opt/nordos-cloud").symlink_to(
        "/ApplicationSpace/NordOS/System/Services/NordCloud"
    )

