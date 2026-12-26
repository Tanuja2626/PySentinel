
import os
import webbrowser
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "status.html")


def generate_dashboard(results):

    rows = ""

    for result in results:

        status = result["status"]

        if status == "OK":
            color = "#16a34a"
        elif status == "WARN":
            color = "#d97706"
        else:
            color = "#dc2626"

        rows += f"""
        <tr>
            <td>{result['name']}</td>
            <td>{result.get('url', '-')}</td>
            <td style="color:{color};font-weight:bold">
                {status}
            </td>
            <td>{result['detail']}</td>
        </tr>
        """

    checked_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>PySentinel Status Dashboard</title>
        <meta http-equiv="refresh" content="60">

        <style>
            body {{
                font-family: Arial;
                background: #f1f5f9;
                padding: 30px;
            }}

            h1 {{
                color: #1e293b;
                text-align: center;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
            }}

            th, td {{
                padding: 14px;
                border: 1px solid #ddd;
                text-align: left;
            }}

            th {{
                background: #1e293b;
                color: white;
            }}

            .time {{
                text-align: center;
                margin: 20px;
            }}
        </style>
    </head>

    <body>

        <h1>PySentinel Monitoring Dashboard</h1>

        <p class="time">
            Last Checked: {checked_at}
        </p>

        <table>
            <tr>
                <th>Check Name</th>
                <th>Website</th>
                <th>Status</th>
                <th>Details</th>
            </tr>

            {rows}

        </table>

    </body>
    </html>
    """

    with open(HTML_FILE, "w", encoding="utf-8") as file:
        file.write(html)

    print("Dashboard updated:", HTML_FILE)

    return HTML_FILE


def open_dashboard():
    webbrowser.open("file:///" + HTML_FILE.replace("\\", "/"))
