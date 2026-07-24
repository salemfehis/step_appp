"""
Launcher desktop pour l'application STEP - Dimensionnement.

Ce script démarre le serveur Streamlit en arrière-plan puis ouvre une
fenêtre native (pywebview) qui pointe dessus, donnant l'apparence d'une
vraie application de bureau (pas besoin d'ouvrir un navigateur).

Se compile en .exe autonome avec PyInstaller (voir build_exe.bat).
"""

import os
import sys
import socket
import threading
import time

import webview


def resource_path(relative_path: str) -> str:
    """Retourne le chemin absolu, que le script tourne normalement ou
    soit gelé (frozen) dans un .exe PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS  # dossier temporaire créé par PyInstaller
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


def get_free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def run_streamlit(port: int, app_path: str) -> None:
    """Démarre Streamlit dans ce thread (bloquant) via son point d'entrée CLI officiel."""
    from streamlit.web import cli as stcli

    # On se place dans le dossier de l'app pour que .streamlit/ et static/ soient trouvés
    os.chdir(os.path.dirname(app_path))

    sys.argv = [
        "streamlit",
        "run",
        app_path,
        "--server.port", str(port),
        "--server.headless", "true",
        "--server.address", "127.0.0.1",
        "--browser.gatherUsageStats", "false",
        "--global.developmentMode", "false",
    ]
    sys.exit(stcli.main())


def wait_for_server(port: int, timeout: float = 20.0) -> bool:
    """Attend que le serveur Streamlit réponde avant d'ouvrir la fenêtre."""
    import urllib.request

    deadline = time.time() + timeout
    url = f"http://127.0.0.1:{port}"
    while time.time() < deadline:
        try:
            urllib.request.urlopen(url, timeout=1)
            return True
        except Exception:
            time.sleep(0.4)
    return False


def main() -> None:
    app_path = resource_path("app.py")
    port = get_free_port()

    t = threading.Thread(target=run_streamlit, args=(port, app_path), daemon=True)
    t.start()

    wait_for_server(port)

    window = webview.create_window(
        "STEP - Dimensionnement",
        f"http://127.0.0.1:{port}",
        width=1400,
        height=880,
        min_size=(1000, 700),
    )
    webview.start()


if __name__ == "__main__":
    main()
