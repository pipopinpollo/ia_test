import html
import json
import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from main import app


def main() -> None:
    with TestClient(app) as client:
        response = client.post("/simulator/run")
        response.raise_for_status()
        result = response.json()

    output_dir = Path("dist")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    champion = html.escape(result["champion"])
    final = result["final"]
    score = f"{final['home_team']} {final['home_goals']} - {final['away_goals']} {final['away_team']}"
    page = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Simulador Mundial 2026</title>
  <style>
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: system-ui, sans-serif;
      color: #f8fafc;
      background: linear-gradient(135deg, #071b34, #0d6b5d);
    }}
    main {{
      width: min(680px, calc(100% - 48px));
      padding: 48px;
      text-align: center;
      border: 1px solid rgba(255,255,255,.22);
      border-radius: 24px;
      background: rgba(3, 18, 35, .72);
      box-shadow: 0 24px 70px rgba(0,0,0,.35);
    }}
    .trophy {{ font-size: 72px; }}
    h1 {{ margin-bottom: 8px; font-size: clamp(2rem, 6vw, 4rem); }}
    h2 {{ color: #5eead4; font-size: clamp(2rem, 8vw, 5rem); }}
    a {{ color: #93c5fd; }}
  </style>
</head>
<body>
  <main>
    <div class="trophy">🏆</div>
    <p>Pipeline CI/CD - Simulador Mundial 2026</p>
    <h1>Campeón</h1>
    <h2>{champion}</h2>
    <p>Final: {html.escape(score)}</p>
    <p><a href="result.json">Ver resultado completo en JSON</a></p>
  </main>
</body>
</html>
"""
    (output_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"Campeón generado para GitHub Pages: {result['champion']}")


if __name__ == "__main__":
    main()
