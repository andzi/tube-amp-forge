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

        # Start without a file: the first-run wizard can consume a file-open request.
        process = subprocess.Popen(
            ["eeschema"],
            cwd=source.parent,
            stdout=output,
            stderr=subprocess.STDOUT,
        )
        try:
            main_window = None
            setup_dismissed = False
            deadline = time.monotonic() + 120
            while time.monotonic() < deadline:
                windows = visible_windows()
                for window_id, title, klass, pid in windows:
                    if not is_blocking_dialog(title):
                        continue
                    activate_window(window_id)
                    if "kicad setup" in title.lower():
                        if not setup_dismissed:
                            # The headless runner renders this wizard as a black
                            # client area. Its WM close control is visible; close
                            # only this modal, then verify Eeschema remains alive.
                            output.write(
                                f"Closing non-rendering KiCad Setup modal {window_id}.\n"
                            )
                            output.flush()
                            run_xdotool("windowclose", window_id, check=False)
                            setup_dismissed = True
                            time.sleep(2)
                            output.write(
                                f"Windows after setup dismissal: {visible_windows()}\\n"
                            )
                            output.flush()
                            tree_after_close = subprocess.run(
                                ["xwininfo", "-root", "-tree"],
                                capture_output=True, text=True
                            )
                            output.write(
                                f"X11 tree after setup dismissal: {tree_after_close.stdout[-8000:]}\\n"
                            )
                            output.flush()
                    else:
                        run_xdotool(
                            "key", "--window", window_id,
                            "--clearmodifiers", "alt+n", check=False
                        )
                        time.sleep(1)

                windows = visible_windows()
                blocking = [
                    (window_id, title) for window_id, title, _, _ in windows
                    if is_blocking_dialog(title)
                ]
                if not blocking:
                    for window_id, title, klass, pid in windows:
                        lowered = title.lower()
                        if (source.stem.lower() in lowered or
                                "schematic editor" in lowered or
                                lowered.strip() == "eeschema" or
                                klass.lower() == "eeschema" or
                                pid == str(process.pid)):
                            main_window = window_id
                            break
                    if main_window:
                        break

                if process.poll() is not None:
                    raise RuntimeError(
                        f"Eeschema exited before opening {source.name}; "
                        f"visible windows: {visible_windows()}; "
                        f"log: {log.read_text(encoding='utf-8', errors='replace')[-5000:]}"
                    )
                time.sleep(1)

            if not main_window:
                tree = subprocess.run(
                    ["xwininfo", "-root", "-tree"],
                    capture_output=True, text=True
                )
                processes = subprocess.run(
                    ["pgrep", "-af", "eeschema"],
                    capture_output=True, text=True
                )
                screenshot = native.with_name("eeschema-debug.xwd")
                subprocess.run(
                    ["xwd", "-root", "-silent", "-out", str(screenshot)],
                    capture_output=True, text=True, check=False
                )
                raise TimeoutError(
                    f"Eeschema did not become ready for {source.name}; "
                    f"visible windows: {visible_windows()}; "
                    f"X11 tree: {tree.stdout[-5000:]}; "
                    f"processes: {processes.stdout[-3000:]}; "
                    f"log: {log.read_text(encoding='utf-8', errors='replace')[-5000:]}"
                )

            activate_window(main_window)
            output.write(f"Editor window after setup: {visible_windows()}\\n")
            output.flush()
            run_xdotool("key", "--window", main_window, "--clearmodifiers", "ctrl+o")
            time.sleep(2)
            # wx/GTK file chooser: Ctrl+L focuses its location entry.
            run_xdotool("key", "--clearmodifiers", "ctrl+l", check=False)
            run_xdotool("type", "--clearmodifiers", "--delay", "1", str(source))
            run_xdotool("key", "--clearmodifiers", "Return")
            deadline = time.monotonic() + 60
            opened = False
            while time.monotonic() < deadline:
                windows = visible_windows()
                if any(source.stem.lower() in title.lower() for _, title, _, _ in windows):
                    opened = True
                    break
                if process.poll() is not None:
                    raise RuntimeError(f"Eeschema exited while opening {source}; visible windows: {windows}")
                time.sleep(1)
            if not opened:
                raise TimeoutError(f"File-open request did not load {source}; visible windows: {visible_windows()}")
            main_window = next(
                window_id for window_id, title, _, _ in visible_windows()
                if source.stem.lower() in title.lower()
            )
            activate_window(main_window)
            run_xdotool("key", "--window", main_window, "--clearmodifiers", "ctrl+s")
            deadline = time.monotonic() + 60
            while time.monotonic() < deadline:
                if native.is_file() and native.stat().st_size > 0:
                    break
                for window_id, title, klass, pid in visible_windows():
                    if "save" in title.lower() and window_id != main_window:
                        activate_window(window_id)
                        run_xdotool(
                            "key", "--window", window_id,
                            "--clearmodifiers", "Return", check=False
                        )
                time.sleep(1)

            if not native.is_file() or native.stat().st_size == 0:
                screenshot = native.with_name("eeschema-debug.xwd")
                subprocess.run(
                    ["xwd", "-root", "-silent", "-out", str(screenshot)],
                    capture_output=True, text=True, check=False
                )
                tree = subprocess.run(
                    ["xwininfo", "-root", "-tree"],
                    capture_output=True, text=True
                )
                raise RuntimeError(
                    f"Saving legacy schematic did not create {native}; "
                    f"visible windows: {visible_windows()}; "
                    f"X11 tree: {tree.stdout[-5000:]}; "
                    f"log: {log.read_text(encoding='utf-8', errors='replace')[-5000:]}"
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
