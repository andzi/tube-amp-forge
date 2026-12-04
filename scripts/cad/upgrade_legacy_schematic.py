#!/usr/bin/env python3
"""Open a KiCad 5 legacy schematic in Eeschema and save its native .kicad_sch copy.

Run under Xvfb. KiCad's CLI schematic upgrader handles S-expression formats,
not legacy Eeschema v4 .sch files; legacy conversion is performed by opening
and saving the file in the GUI, as specified by KiCad's migration workflow.
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path


def run_xdotool(*args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["xdotool", *args], check=check, capture_output=True, text=True
    )
    return result.stdout.strip()


def activate_window(window_id: str) -> None:
    # With a window manager present, request EWMH activation first. Fall back
    # to direct X input focus for window managers that do not implement it.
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
            f"windowfocus={focus.stderr.strip()}; "
            f"windows={visible_windows()}"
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
        process = subprocess.Popen(
            ["eeschema", str(source)],
            cwd=source.parent,
            stdout=output,
            stderr=subprocess.STDOUT,
        )
        try:
            main_window = None
            deadline = time.monotonic() + 120
            while time.monotonic() < deadline:
                windows = visible_windows()

                # Complete first-run setup and known migration dialogs before
                # treating the editor window behind them as ready. Eeschema
                # creates its main window before the setup wizard is dismissed.
                for window_id, title, klass, pid in windows:
                    if is_blocking_dialog(title):
                        activate_window(window_id)
                        run_xdotool("key", "--clearmodifiers", "Return", check=False)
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
