#!/usr/bin/env python3
"""Convert a KiCad 5 legacy schematic to native format.

Prefer the KiCad CLI on an isolated copy. Fall back to Eeschema GUI only when
the installed CLI cannot convert the legacy input. The original .sch/cache
files are never passed to a potentially in-place CLI upgrade operation.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def run_xdotool(*args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["xdotool", *args], check=check, capture_output=True, text=True
    )
    return result.stdout.strip()


def activate_window(window_id: str) -> None:
    activate = subprocess.run(
        ["xdotool", "windowactivate", "--sync", window_id],
        capture_output=True, text=True,
    )
    if activate.returncode == 0:
        return
    focus = subprocess.run(
        ["xdotool", "windowfocus", "--sync", window_id],
        capture_output=True, text=True,
    )
    if focus.returncode != 0:
        raise RuntimeError(
            f"cannot activate X11 window {window_id}: "
            f"windowactivate={activate.stderr.strip()}; "
            f"windowfocus={focus.stderr.strip()}; windows={visible_windows()}"
        )


def visible_windows() -> list[tuple[str, str, str, str]]:
    result = subprocess.run(
        ["xdotool", "search", "--onlyvisible", "--name", ".*"],
        capture_output=True, text=True
    )
    if result.returncode:
        return []
    found = []
    for window_id in result.stdout.split():
        title = subprocess.run(
            ["xdotool", "getwindowname", window_id],
            capture_output=True, text=True
        )
        klass = subprocess.run(
            ["xdotool", "getwindowclassname", window_id],
            capture_output=True, text=True
        )
        pid = subprocess.run(
            ["xdotool", "getwindowpid", window_id],
            capture_output=True, text=True
        )
        if title.returncode == 0:
            found.append((
                window_id, title.stdout.strip(),
                klass.stdout.strip() if klass.returncode == 0 else "",
                pid.stdout.strip() if pid.returncode == 0 else ""
            ))
    return found


def is_blocking_dialog(title: str) -> bool:
    lowered = title.lower()
    return any(token in lowered for token in (
        "configure kicad",
        "configure global symbol library table",
        "project rescue helper",
        "kicad setup",
        "confirmation",
    ))


def try_cli_conversion(source: Path, native: Path, log) -> bool:
    """Try sch upgrade on a temporary copy; accept only a native S-expression."""
    cli = shutil.which("kicad-cli")
    if not cli:
        log.write("CLI conversion skipped: kicad-cli not found.\n")
        return False

    with tempfile.TemporaryDirectory(prefix="taf-kicad-cli-") as temp_name:
        temp_dir = Path(temp_name)
        trial = temp_dir / source.name
        shutil.copy2(source, trial)
        cache = source.with_name(source.stem + "-cache.lib")
        if cache.is_file():
            shutil.copy2(cache, temp_dir / cache.name)

        try:
            result = subprocess.run(
                [cli, "sch", "upgrade", str(trial)],
                cwd=temp_dir, capture_output=True, text=True, timeout=60,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            log.write(f"CLI conversion could not complete: {exc}\n")
            return False

        log.write("=== isolated kicad-cli sch upgrade attempt ===\n")
        log.write(f"command: {cli} sch upgrade {trial.name}\n")
        log.write(f"return code: {result.returncode}\n")
        log.write(f"stdout: {result.stdout[-4000:]}\n")
        log.write(f"stderr: {result.stderr[-4000:]}\n")

        candidates = (trial.with_suffix(".kicad_sch"), trial)
        for candidate in candidates:
            if candidate.is_file():
                data = candidate.read_bytes()
                if data.lstrip().startswith(b"(kicad_sch"):
                    native.write_bytes(data)
                    log.write(
                        f"CLI conversion accepted: {candidate.name} -> "
                        f"{native.name} ({len(data)} bytes)\n"
                    )
                    return True

        log.write(
            "CLI did not produce a native (kicad_sch ...) document; "
            "falling back to Eeschema GUI.\n"
        )
        return False


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: upgrade_legacy_schematic.py INPUT.sch", file=sys.stderr)
        return 2

    source = Path(sys.argv[1]).resolve()
    native = source.with_suffix(".kicad_sch")
    log = source.with_suffix(".eeschema-conversion.log")
    if not source.is_file():
        raise SystemExit(f"missing legacy schematic: {source}")
    native.unlink(missing_ok=True)

    with log.open("w", encoding="utf-8") as output:
        if try_cli_conversion(source, native, output):
            return 0

        # First launch initializes KiCad's profile. The file-open request on
        # this launch is intentionally avoided: the first-run wizard consumes it.
        bootstrap = subprocess.Popen(
            ["eeschema"],
            cwd=source.parent,
            stdout=output,
            stderr=subprocess.STDOUT,
        )
        process = bootstrap
        try:
            setup_dismissed = False
            editor_window = None
            deadline = time.monotonic() + 120
            while time.monotonic() < deadline:
                windows = visible_windows()
                for window_id, title, klass, pid in windows:
                    if is_blocking_dialog(title) and "kicad setup" in title.lower():
                        activate_window(window_id)
                        output.write(f"Closing first-run KiCad Setup modal {window_id}.\\n")
                        output.flush()
                        run_xdotool("windowclose", window_id, check=False)
                        setup_dismissed = True
                        time.sleep(2)
                        break
                windows = visible_windows()
                if setup_dismissed:
                    for window_id, title, klass, pid in windows:
                        if "schematic editor" in title.lower() or "untitled" in title.lower():
                            editor_window = window_id
                            break
                    if editor_window:
                        break
                if bootstrap.poll() is not None:
                    raise RuntimeError(
                        f"KiCad bootstrap exited unexpectedly; windows={visible_windows()}"
                    )
                time.sleep(1)

            if not setup_dismissed or not editor_window:
                raise TimeoutError(
                    f"KiCad first-run setup did not initialize; "
                    f"windows={visible_windows()}"
                )

            # Closing the wizard causes KiCad to persist its profile. Confirm
            # that the profile has been materialized before relaunching with a file.
            config_file = Path.home() / ".config" / "kicad" / "10.0" / "kicad_common.json"
            config_home_value = __import__("os").environ.get("KICAD_CONFIG_HOME")
            if config_home_value:
                config_file = Path(config_home_value) / "10.0" / "kicad_common.json"
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                if config_file.is_file() and config_file.stat().st_size > 100:
                    break
                time.sleep(0.5)
            if not config_file.is_file() or config_file.stat().st_size <= 100:
                raise RuntimeError(
                    f"KiCad did not persist initialized settings at {config_file}"
                )

            activate_window(editor_window)
            run_xdotool("key", "--window", editor_window, "--clearmodifiers", "ctrl+q", check=False)
            try:
                bootstrap.wait(timeout=20)
            except subprocess.TimeoutExpired:
                bootstrap.terminate()
                try:
                    bootstrap.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    bootstrap.kill()
                    bootstrap.wait()

            # A fresh Eeschema process now sees a valid KiCad profile, so the
            # command-line document-open request is no longer intercepted by
            # the first-run wizard. This avoids GTK portal file chooser/FUSE
            # dependencies in the headless runner.
            process = subprocess.Popen(
                ["eeschema", str(source)],
                cwd=source.parent,
                stdout=output,
                stderr=subprocess.STDOUT,
            )
            deadline = time.monotonic() + 90
            main_window = None
            while time.monotonic() < deadline:
                windows = visible_windows()
                for window_id, title, klass, pid in windows:
                    if source.stem.lower() in title.lower():
                        main_window = window_id
                        break
                if main_window:
                    break
                if process.poll() is not None:
                    raise RuntimeError(
                        f"Eeschema exited while loading {source}; windows={visible_windows()}"
                    )
                time.sleep(1)

            if not main_window:
                screenshot = native.with_name("eeschema-debug.xwd")
                subprocess.run(
                    ["xwd", "-root", "-silent", "-out", str(screenshot)],
                    capture_output=True, text=True, check=False
                )
                tree = subprocess.run(
                    ["xwininfo", "-root", "-tree"],
                    capture_output=True, text=True
                )
                raise TimeoutError(
                    f"Eeschema did not load {source}; windows={visible_windows()}; "
                    f"X11 tree={tree.stdout[-5000:]}"
                )

            activate_window(main_window)
            run_xdotool("key", "--window", main_window, "--clearmodifiers", "ctrl+s")
            deadline = time.monotonic() + 60
            while time.monotonic() < deadline:
                if native.is_file() and native.stat().st_size > 0:
                    break
                time.sleep(1)

            if not native.is_file() or native.stat().st_size == 0:
                screenshot = native.with_name("eeschema-debug.xwd")
                subprocess.run(
                    ["xwd", "-root", "-silent", "-out", str(screenshot)],
                    capture_output=True, text=True, check=False
                )
                raise RuntimeError(
                    f"Saving legacy schematic did not create {native}; "
                    f"visible windows: {visible_windows()}"
                )
            if not native.read_text(encoding="utf-8", errors="replace").lstrip().startswith("(kicad_sch"):
                raise RuntimeError(f"native schematic has an unexpected header: {native}")

            activate_window(main_window)
            run_xdotool("key", "--clearmodifiers", "ctrl+q", check=False)
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                process.terminate()
                process.wait(timeout=5)
            print(f"Converted {source.name} -> {native.name} ({native.stat().st_size} bytes)")
            return 0
        except Exception:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
            raise


if __name__ == "__main__":
    raise SystemExit(main())
